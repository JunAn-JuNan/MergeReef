using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.IO;
using System.Linq;
using System.Threading;
using System.Threading.Tasks;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Interop;
using System.Windows.Media;
using System.Windows.Media.Imaging;
using System.Windows.Threading;
using Forms=System.Windows.Forms;

[assembly:System.Reflection.AssemblyTitle("MergeWild Pet")]
[assembly:System.Reflection.AssemblyDescription("MergeWild 桌面伙伴 · 独立试用版")]
[assembly:System.Reflection.AssemblyVersion("0.1.0.0")]

namespace MergeWildPet {
    internal sealed class Program {
        internal static bool Testing;
        readonly Application app;
        readonly Prefs prefs;
        readonly Companion pet;
        readonly PanelView panel;
        Forms.NotifyIcon tray;
        readonly DispatcherTimer poll=new DispatcherTimer();
        readonly DispatcherTimer announcements=new DispatcherTimer();
        readonly Queue<Notice> queue=new Queue<Notice>();
        RepoMonitor monitor;
        CancellationTokenSource session;
        bool ending;
        readonly string output=Path.Combine(AppDomain.CurrentDomain.BaseDirectory,"out");
        [STAThread]
        public static int Main(string[] args){
            Testing=args.Contains("--self-test")||args.Contains("--window-test");
            try{
                bool first;
                using(var signal=new EventWaitHandle(false,EventResetMode.AutoReset,
                    Testing?null:@"Local\MergeWildPet_0p1_Open",out first)){
                    if(!first&&!Testing){signal.Set();return 0;}
                    var app=new Application{ShutdownMode=ShutdownMode.OnExplicitShutdown};
                    var program=new Program(app);
                    if(Testing){
                        program.Diagnostic(args.Contains("--window-test"));
                        return 0;
                    }
                    var registration=ThreadPool.RegisterWaitForSingleObject(signal,(s,t)=>
                        app.Dispatcher.BeginInvoke(new Action(program.OpenPanel)),null,-1,false);
                    try{
                        program.Start();
                        return app.Run();
                    }finally{
                        registration.Unregister(null);
                        program.DisposeTray();
                    }
                }
            }catch(Exception e){
                if(Testing){
                    string dir=Path.Combine(AppDomain.CurrentDomain.BaseDirectory,"out");
                    Directory.CreateDirectory(dir);
                    File.WriteAllText(Path.Combine(dir,"check.txt"),e.ToString());
                }else MessageBox.Show("桌宠启动或运行出错。\n"+e.GetBaseException().Message,"MergeWild Pet");
                return 1;
            }
        }
        internal Program(Application a){
            app=a;prefs=Testing?new Prefs():Prefs.Load();
            pet=new Companion(prefs);
            panel=new PanelView(pet,prefs);
            pet.ShowPanel+=OpenPanel;
            pet.Follow+=Follow;
            panel.ToggleWatch=ToggleWatch;
            panel.HidePet=Hide;
            panel.Quit=Exit;
            poll.Tick+=async(s,e)=>{poll.Stop();await Refresh();};
            announcements.Interval=TimeSpan.FromMilliseconds(850);
            announcements.Tick+=(s,e)=>{
                if(queue.Count==0){announcements.Stop();return;}
                if(!pet.Busy && pet.IsVisible){
                    var item=queue.Dequeue();
                    pet.Say(item.Kind,item.Text,9,item.Url);
                }
            };
        }
        void Start(){
            BuildTray();
            app.SessionEnding+=(s,e)=>Exit();
            Microsoft.Win32.SystemEvents.DisplaySettingsChanged+=DisplayChanged;
            pet.Show();
        }
        void DisplayChanged(object s,EventArgs e){
            app.Dispatcher.BeginInvoke(new Action(()=>{
                if(ending)return;
                pet.Restore();
                if(panel.Form.IsVisible)panel.Place();
            }));
        }
        void OpenPanel(){
            if(ending)return;
            if(!pet.IsVisible)pet.Show();
            panel.Show();
        }
        void Hide(){panel.Form.Hide();pet.Hide();}
        void BuildTray(){
            var menu=new Forms.ContextMenuStrip();
            menu.Items.Add("打开桌宠面板",null,(s,e)=>OpenPanel());
            menu.Items.Add("喂一口",null,(s,e)=>{pet.Show();pet.Feed();});
            menu.Items.Add("GitHub 提醒…",null,(s,e)=>{OpenPanel();panel.Tab(true);});
            menu.Items.Add(new Forms.ToolStripSeparator());
            var visible=menu.Items.Add("藏入托盘",null,(s,e)=>{
                if(pet.IsVisible)Hide();else {pet.Show();pet.Stroke();}
            });
            menu.Opening+=(s,e)=>visible.Text=pet.IsVisible?"藏入托盘":"显示桌宠";
            menu.Items.Add("回到右下角",null,(s,e)=>{pet.Recenter();pet.Show();});
            menu.Items.Add("退出桌宠",null,(s,e)=>Exit());
            tray=new Forms.NotifyIcon{Text="MergeWild Pet · 双击打开面板",ContextMenuStrip=menu};
            using(var stream=Library.Open("app.ico"))
                tray.Icon=new System.Drawing.Icon(stream,32,32);
            tray.DoubleClick+=(s,e)=>OpenPanel();
            tray.Visible=true;
        }
        void DisposeTray(){
            if(tray==null)return;
            tray.Visible=false;tray.ContextMenuStrip.Dispose();tray.Icon.Dispose();tray.Dispose();tray=null;
        }
        void Exit(){
            if(ending)return;
            ending=true;
            Microsoft.Win32.SystemEvents.DisplaySettingsChanged-=DisplayChanged;
            StopWatch();
            prefs.Save();DisposeTray();
            panel.AllowClose=true;panel.Form.Close();pet.Release();
            app.Shutdown();
        }
        internal static void Follow(string url){
            Uri uri;
            if(Testing||!Uri.TryCreate(url,UriKind.Absolute,out uri)||uri.Scheme!="https"||
                uri.Host!="github.com"||uri.UserInfo.Length!=0||!uri.IsDefaultPort)return;
            try {Process.Start(new ProcessStartInfo(uri.AbsoluteUri){UseShellExecute=true});}
            catch(System.ComponentModel.Win32Exception){MessageBox.Show("未能打开默认浏览器。","MergeWild Pet");}
        }
        void StopWatch(){
            var old=session;session=null;monitor=null;
            if(old!=null){old.Cancel();old.Dispose();}
            poll.Stop();queue.Clear();announcements.Stop();pet.ClearNotice();
            panel.SetStatus(false,"离线陪伴中 · 未连接 GitHub");
        }
        async void ToggleWatch(){
            if(session!=null){StopWatch();return;}
            string repo=panel.Repository,branch=panel.Branch;
            if(!RepoMonitor.ValidRepo(repo)){panel.SetStatus(false,"请填写 owner/repo 格式的公开仓库");return;}
            if(!RepoMonitor.ValidBranch(branch)){panel.SetStatus(false,"分支名无效，也可以留空");return;}
            if(Testing)return;
            prefs.Repo=repo;prefs.Branch=branch;prefs.Save();
            session=new CancellationTokenSource();
            monitor=new RepoMonitor(repo,branch);
            await Refresh();
        }
        async Task Refresh(){
            var current=session;
            if(current==null)return;
            panel.SetStatus(true,"正在查询公开记录…");
            var token=current.Token;
            var source=monitor;
            int delay=360;
            try {
                var result=await Task.Run(()=>source.PollAsync(token),token);
                if(current!=session)return;
                delay=Math.Max(delay,result.RetrySeconds);
                panel.SetStatus(true,DateTime.Now.ToString("HH:mm")+" · "+result.Status);
                if(result.CiChecked){
                    var ci=result.Ci;
                    pet.Badge=ci!=null&&(ci.Kind=="running"||ci.Kind=="failure")?ci.Kind:null;
                    pet.BadgeUrl=pet.Badge==null?null:ci.Url;
                }
                foreach(var item in result.Events.AsEnumerable().Reverse())panel.AddHistory(item);
                if(pet.IsVisible){
                    foreach(var item in result.Events.Take(5))queue.Enqueue(item);
                    if(queue.Count>0)announcements.Start();
                }
            }catch(OperationCanceledException){if(current!=session)return;}
            catch(Exception){if(current==session)panel.SetStatus(true,"暂时无法获取数据，稍后重试");}
            if(current!=session)return;
            poll.Interval=TimeSpan.FromSeconds(delay);poll.Start();
        }
        static void Require(bool ok,string label){if(!ok)throw new Exception(label);}
        void Capture(Window w,string name){
            // A never-shown WPF Window is collapsed. Lay out its content as
            // a detached visual in the headless test instead.
            bool detached=!w.IsVisible;
            var root=detached?(FrameworkElement)w.Content:w;
            if(detached)w.Content=null;
            root.Measure(new Size(w.Width,w.Height));root.Arrange(new Rect(0,0,w.Width,w.Height));root.UpdateLayout();
            var bitmap=new RenderTargetBitmap((int)w.Width,(int)w.Height,96,96,PixelFormats.Pbgra32);
            bitmap.Render(root);
            if(detached)w.Content=root;
            var pixels=new int[bitmap.PixelWidth*bitmap.PixelHeight];
            bitmap.CopyPixels(pixels,bitmap.PixelWidth*4,0);
            Require(pixels.Count(c=>c!=0)>800,"Empty preview "+name);
            if(detached)return;
            var png=new PngBitmapEncoder();png.Frames.Add(BitmapFrame.Create(bitmap));
            using(var f=File.Create(Path.Combine(output,name+".png")))png.Save(f);
        }
        void Diagnostic(bool windows){
            Directory.CreateDirectory(output);
            if(windows){
                BuildTray();pet.Show();panel.Show();
                var frame=new DispatcherFrame();
                var timer=new DispatcherTimer{Interval=TimeSpan.FromMilliseconds(450)};
                timer.Tick+=(s,e)=>{timer.Stop();frame.Continue=false;};
                timer.Start();Dispatcher.PushFrame(frame);
                Require(tray.Visible && pet.IsLoaded && panel.Form.IsLoaded,"Window initialization");
            }
            Require(Library.Animals.Length==122,"Animal count");
            int napFrames=0;
            foreach(var a in Library.Animals){
                for(int i=0;i<32;i++){
                    var frame=a.Frame(i);Require(frame.PixelWidth==64&&frame.PixelHeight==56,"Sprite "+a.Id);
                }
                pet.Select(a.Id);pet.Advance(.05);
                if(a.NapSheet!=null){
                    pet.Nap();
                    for(int i=0;i<8;i++){
                        Require(a.SleepFrame(i/8.0).PixelWidth==64,"Sleep frame "+a.Id);
                        napFrames++;
                    }
                    Capture(pet,"sleep-"+a.Id);
                }
                Require(pet.Center>=pet.Work.Left&&pet.Center<=pet.Work.Right,"Position");
            }
            panel.Select(Library.Find("fennec"));
            Capture(panel.Form,"companions");
            pet.Stroke();pet.Advance(.25);Capture(pet,"pet");
            panel.Tab(true);Capture(panel.Form,"watch");
            panel.UI<TextBox>("Repo").Text="https://anything.invalid/";
            panel.Btn("Watch").RaiseEvent(new RoutedEventArgs(Button.ClickEvent));
            Require(panel.UI<TextBlock>("Status").Text.Contains("owner/repo"),"Reject arbitrary URLs");
            panel.UI<TextBox>("Repo").Text="example/tidepool";
            panel.SetStatus(false,"离线陪伴中");
            for(int i=0;i<6;i++){
                panel.Demo(i);pet.Advance(.16);Require(pet.ActiveKind==Library.Kinds[i],"Test notice");
                Capture(pet,"demo-"+Library.Kinds[i]);
            }
            pet.Nap();Require(pet.Sleeping,"Sleep");
            Require(napFrames>=8 && pet.Animal.NapSheet=="nap","Desktop fox nap");
            Capture(pet,"sleeping");
            pet.Feed();Require(!pet.Sleeping,"Feed wakes");
            panel.UI<TextBox>("Query").Text="水豚";
            var items=panel.UI<System.Windows.Controls.Primitives.UniformGrid>("Roster");
            Require(items.Children.Count==1,"Search");
            ((Button)items.Children[0]).RaiseEvent(new RoutedEventArgs(Button.ClickEvent));
            Require(prefs.Pet=="capybara","Selection");
            panel.AddHistory(new Notice{Kind="success",Text="模拟检查成功",Url=null});
            Capture(panel.Form,"history");
            if(windows)panel.Form.Hide();
            for(int i=0;i<1600;i++)pet.Advance(.10);
            Require(pet.Sleeping,"Idle sleep");
            Require(session==null&&!poll.IsEnabled,"Offline default");
            if(windows){
                Hide();Require(!pet.IsVisible,"Hide");
                OpenPanel();Require(pet.IsVisible&&panel.Form.IsVisible,"Restore");
                DisposeTray();
            }
            panel.AllowClose=true;panel.Form.Close();pet.Release();
            File.WriteAllText(Path.Combine(output,"check.txt"),"OK: 122 animals, 3904 frames + "+napFrames+" sleep frames, 6 notices, interaction states, settings panel, offline default, window test = "+windows);
        }
    }
}
