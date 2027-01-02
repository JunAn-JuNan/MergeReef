using System;
using System.Diagnostics;
using System.Runtime.InteropServices;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Shapes;
using System.Windows.Input;
using System.Windows.Media;
using System.Windows.Interop;
using System.Windows.Threading;
using Forms=System.Windows.Forms;

namespace MergeWildPet {
    internal sealed class Companion:Window {
        readonly Canvas layer=new Canvas();
        readonly Image pet=new Image(),token=new Image();
        readonly Image[] sparks=new Image[6];
        readonly Ellipse shadow=new Ellipse{Fill=new SolidColorBrush(Color.FromArgb(60,18,38,50))};
        readonly ScaleTransform direction=new ScaleTransform(-1,1);
        readonly RotateTransform spin=new RotateTransform();
        readonly TextBlock message=new TextBlock{Foreground=Brushes.White,FontFamily=new FontFamily("Microsoft YaHei UI"),
            FontSize=13,FontWeight=FontWeights.SemiBold,TextTrimming=TextTrimming.CharacterEllipsis,MaxWidth=215};
        readonly Border bubble=new Border{CornerRadius=new CornerRadius(11),Padding=new Thickness(11,6,11,6),
            BorderThickness=new Thickness(1.5),BorderBrush=Brushes.White,Cursor=Cursors.Hand};
        readonly DispatcherTimer frames=new DispatcherTimer(DispatcherPriority.Background);
        readonly Stopwatch elapsed=Stopwatch.StartNew();
        readonly Random random=new Random();
        readonly Prefs prefs;
        internal Animal Animal;
        internal bool Sleeping;
        internal event Action ShowPanel,Changed;
        internal event Action<string> Follow;
        internal string Badge;
        internal string BadgeUrl;
        internal bool Busy {get {return held || clock<until;}}
        internal double Center,Floor;
        internal double Scale=1;
        internal Rect Work;
        internal bool InPanel;
        internal string ActiveKind {get{return clock<until?kind:Sleeping?"sleep":Badge;}}
        internal ImageSource CurrentFrame {get{return pet.Source;}}
        const double NapStep=.36;
        bool held,dragging,walking;
        double clock,until,started,nextWalk,lastTouch,target,phase,startX,startY,heading=-1;
        Point down;
        string kind,link;
        int taps;
        [DllImport("user32.dll")] static extern int GetWindowLong(IntPtr hwnd,int index);
        [DllImport("user32.dll")] static extern int SetWindowLong(IntPtr hwnd,int index,int value);

        internal Companion(Prefs p) {
            prefs=p;
            Title="MergeWild Pet";
            WindowStyle=WindowStyle.None; ResizeMode=ResizeMode.NoResize; AllowsTransparency=true;
            ShowActivated=false; ShowInTaskbar=false; Topmost=p.Top; Background=null;
            UseLayoutRounding=true; SnapsToDevicePixels=true; WindowStartupLocation=WindowStartupLocation.Manual;
            using(var g=System.Drawing.Graphics.FromHwnd(IntPtr.Zero)) Scale=g.DpiX/96.0;
            Content=layer;
            layer.Children.Add(shadow);layer.Children.Add(pet);
            pet.RenderTransformOrigin=new Point(.5,.5);pet.RenderTransform=direction;pet.Cursor=Cursors.Hand;
            RenderOptions.SetBitmapScalingMode(layer,BitmapScalingMode.NearestNeighbor);
            for(int i=0;i<sparks.Length;i++){
                var spark=new Image{Source=Library.Pic("star"),Width=16,Height=16,IsHitTestVisible=false};
                layer.Children.Add(sparks[i]=spark);
            }
            token.RenderTransformOrigin=new Point(.5,.5);token.RenderTransform=spin;
            layer.Children.Add(token);layer.Children.Add(bubble);bubble.Child=message;
            bubble.MouseLeftButtonUp+=(s,e)=>{e.Handled=true;if(link!=null && clock<until)Follow(link);else ShowPanel();};
            token.MouseLeftButtonUp+=(s,e)=>{
                e.Handled=true;string url=Sleeping?null:clock<until?link:BadgeUrl;
                if(url!=null)Follow(url);else Stroke();
            };
            pet.MouseLeftButtonDown+=Press;
            pet.MouseMove+=MovePet;
            pet.MouseLeftButtonUp+=Lift;
            pet.LostMouseCapture+=(s,e)=>{held=false;dragging=false;};
            MouseRightButtonUp+=(s,e)=>{if(!held)ShowPanel();e.Handled=true;};
            SourceInitialized+=(s,e)=>{
                var handle=new WindowInteropHelper(this).Handle;
                SetWindowLong(handle,-20,GetWindowLong(handle,-20)|0x08000000|0x80); // Tool window, no activation.
            };
            frames.Tick+=(s,e)=>{
                double dt=Math.Min(Sleeping?.45:.15,elapsed.Elapsed.TotalSeconds);elapsed.Restart();Advance(dt);
            };
            IsVisibleChanged+=(s,e)=>{if(IsVisible){elapsed.Restart();frames.Start();}else frames.Stop();};
            Select(p.Pet);
            Restore();
            if(!Program.Testing)Say("star","摸摸我 · 双击喂食 · 右键设置",8,null);
        }
        internal Rect Area(Forms.Screen screen){
            var r=screen.WorkingArea;
            return new Rect(r.Left/Scale,r.Top/Scale,r.Width/Scale,r.Height/Scale);
        }
        internal void Restore(){
            walking=false;nextWalk=clock+8;
            Work=Area(Forms.Screen.PrimaryScreen);
            var anchor=new Point(prefs.X,prefs.Y);
            foreach(var screen in Forms.Screen.AllScreens){
                if(!Area(screen).Contains(anchor))continue;
                Work=Area(screen);Center=anchor.X;Floor=anchor.Y;
                Constrain();Draw();return;
            }
            Center=Work.Right-Math.Max(165,prefs.Size*40);
            Floor=Work.Bottom-14;
            Constrain();Draw();
        }
        void Constrain(){
            Center=Library.Clamp(Center,Work.Left+pet.Width/2,Work.Right-pet.Width/2);
            Floor=Library.Clamp(Floor,Work.Top+Height-10,Work.Bottom-4);
        }
        internal void Recenter(){
            prefs.X=double.NaN;prefs.Y=double.NaN;walking=false;
            Restore();Wake();prefs.Save();
        }
        internal void Select(string id){
            Animal=Library.Find(id);prefs.Pet=Animal.Id;
            until=0;phase=0;Wake();
            ResizePet();
        }
        internal void ResizePet(){
            if(walking)Wake();
            double k=prefs.Size;
            pet.Width=64*k;pet.Height=56*k;
            Width=Math.Max(268,pet.Width+100);Height=pet.Height+124;
            shadow.Width=pet.Width*.64;shadow.Height=4+k;
            if(Work.Width>0){Constrain();Draw();}
        }
        internal void Wake(){
            bool wasAsleep=Sleeping;
            Sleeping=false;walking=false;lastTouch=clock;nextWalk=clock+8+random.Next(4);
            if(wasAsleep){elapsed.Restart();Draw();}
        }
        internal void Nap(){
            walking=false;Sleeping=true;until=0;started=clock;
            elapsed.Restart();Draw();Notify();
        }
        void Notify(){if(Changed!=null)Changed();}
        internal void Say(string effect,string text,double seconds,string url){
            Wake();
            kind=effect;link=url;started=clock;until=clock+seconds;
            message.Text=text+(url==null?"":"  ↗");
            bubble.Background=new SolidColorBrush(effect=="failure"?Color.FromRgb(146,48,51):
                effect=="success"||effect=="merged"?Color.FromRgb(5,104,87):Color.FromRgb(18,45,64));
            bubble.Visibility=Visibility.Visible;
            bubble.Measure(new Size(250,48));
            Draw();Notify();
        }
        internal void ClearNotice(){
            Badge=BadgeUrl=null;
            if(link!=null)until=0;
            Draw();
        }
        internal void Stroke(){
            string[] lines={"嘿，我在呢！","再摸一下？","今天也辛苦啦。","要不要来条小鱼？","陪你写一会儿代码。"};
            Say("heart",Sleeping?"睡醒啦！":lines[taps++%lines.Length],2.4,null);
        }
        internal void Feed(){
            heading=Center<Work.Left+Work.Width*.5?1:-1;
            Say("snack","开饭啦！",2.6,null);
        }
        void Press(object s,MouseButtonEventArgs e){
            e.Handled=true;
            if(e.ClickCount>=2){Feed();return;}
            down=CursorPos();startX=Center;startY=Floor;
            walking=false;held=pet.CaptureMouse();dragging=false;
        }
        Point CursorPos(){
            var pos=Forms.Control.MousePosition;
            return new Point(pos.X/Scale,pos.Y/Scale);
        }
        void MovePet(object s,MouseEventArgs e){
            if(!held)return;
            var diff=CursorPos()-down;
            if(!dragging && diff.Length<4)return;
            dragging=true;Wake();until=0;
            Work=Area(Forms.Screen.FromPoint(Forms.Control.MousePosition));
            Center=startX+diff.X;Floor=startY+diff.Y;
            Constrain();Draw();
        }
        void Lift(object s,MouseButtonEventArgs e){
            if(!held)return;
            bool moved=dragging;
            pet.ReleaseMouseCapture();
            if(moved){
                prefs.X=Center;prefs.Y=Floor;prefs.Save();Wake();Draw();Notify();
            }else Stroke();
            e.Handled=true;
        }
        internal void Advance(double dt){
            clock+=dt;
            if(!held && !Sleeping && !InPanel && clock>=until){
                if(clock-lastTouch>150 && Badge!="running")Nap();
                if(!Sleeping && !walking && prefs.Roam && clock>=nextWalk){
                    double home=double.IsNaN(prefs.X)?Work.Right-Math.Max(165,prefs.Size*40):prefs.X;
                    if(Math.Abs(home-Center)>260)home=Center;
                    target=Library.Clamp(home+random.Next(-121,122),Work.Left+pet.Width/2,Work.Right-pet.Width/2);
                    heading=target>Center?1:-1;
                    walking=true;phase=0;
                }
            }
            walking=walking && prefs.Roam && !InPanel && !Sleeping;
            if(Sleeping){Draw();return;}
            double period=Animal.Cycle*(walking?1:1.7);
            phase=(phase+dt/period)%1;
            if(walking){
                double stride=Animal.Stride*prefs.Size;
                double step=Math.Min(Math.Abs(target-Center),stride*dt/period);
                Center+=heading*step;
                if(Math.Abs(target-Center)<.01){walking=false;nextWalk=clock+12+random.Next(13);}
            }
            Draw();
        }
        static void Place(UIElement item,double x,double y){
            Canvas.SetLeft(item,Math.Round(x));Canvas.SetTop(item,Math.Round(y));
        }
        internal void Draw(){
            bool active=clock<until;
            double k=prefs.Size,age=clock-started;
            double shift=active && kind=="snack"?Math.Max(0,Math.Min(1,age/1.12)):0;
            bool meal=active && kind=="snack";
            bool joy=active && (kind=="heart" || kind=="success" || kind=="merged" || (meal && age>=1.12));
            double bounce=joy?Math.Max(0,1-(meal?age-1.12:age)/1.45):0;
            int anchor=Sleeping?Animal.NapAnchor:Animal.Anchor;
            bool floats=anchor==28;
            double lift=floats?(Sleeping?2:10+7*Math.Sin(2.6*clock)):0;
            double drift=0;
            if(Sleeping && Animal.NapDrift){
                // Only the sprite moves. The window and saved home stay put.
                double wave=age*Math.PI/(NapStep*8);
                drift=heading*k*1.5*Math.Sin(wave);
                lift+=k*.6*Math.Sin(2*wave);
            }
            if(held)lift+=8;
            if(walking && Animal.Gait=="hop")lift+=Math.Max(0,Math.Sin(phase*6.283)-.24)*8*k;
            if(joy)lift+=bounce*Math.Abs(Math.Sin((meal?age-1.12:age)*7))*k*10;
            // On the wetland sheets the waterline is nine pixels above the ground.
            double top=Height-14-pet.Height-lift+(anchor==43?9*k:0);
            // Shift the canvas at the screen edges so a long notification
            // still fits even when the animal is standing in the corner.
            double left=Library.Clamp(Center-Width/2,Work.Left,Work.Right-Width);
            double cx=Center-left+drift;
            Left=Math.Round(left);Top=Math.Round(Floor-Height+10);
            pet.Source=Sleeping?Animal.SleepFrame((int)((age+1e-8)/NapStep)%8):
                Animal.Frame((walking||held||Animal.Floats?0:16)+(int)(phase*16)%16);
            direction.ScaleX=heading;
            Place(pet,cx-pet.Width/2,top);
            shadow.Opacity=floats?.28:.80-Math.Min(.57,lift/68);
            shadow.Width=pet.Width*(.65-Math.Min(.28,lift/155));
            Place(shadow,cx-shadow.Width/2,Height-14-3*k-shadow.Height/2);
            string mark=ActiveKind;
            if(meal&&shift>=1)mark="heart";
            token.Visibility=mark==null?Visibility.Collapsed:Visibility.Visible;
            if(mark!=null){
                token.Source=Library.Pic(mark);token.Cursor=Cursors.Hand;
                double dim=mark=="sleep"?20+4*k:34;
                double x=cx+heading*pet.Width*.26, y=top-28+3*Math.Sin(clock*3.6);
                if(mark=="sleep")y=top+Animal.NapTop*k-dim-5+2*Math.Sin(age*2);
                if(mark=="snack"){
                    x=cx+heading*(pet.Width*.35+44*(1-shift));
                    y=top+pet.Height*.54-58*(1-shift)-25*Math.Sin(shift*Math.PI);
                    dim*=1-Math.Pow(shift,5);
                }
                if(mark=="heart")y-=Math.Min(16,age*9);
                spin.Angle=mark=="running"?180*Library.Clamp((clock%3-2.5)*2,0,1):
                    mark=="failure"?10*Math.Sin(clock*6):mark=="merged"?13*Math.Sin(clock*8):0;
                token.Width=dim;token.Height=dim;Place(token,Library.Clamp(x-dim/2,0,Width-dim),y);
            }
            for(int i=0;i<sparks.Length;i++){
                var s=sparks[i];
                s.Visibility=bounce>0?Visibility.Visible:Visibility.Collapsed;
                if(bounce<=0)continue;
                double a=i*1.047, radius=pet.Width*(1-.6*bounce);
                s.Opacity=bounce;Place(s,cx+Math.Cos(a)*radius-8,top+pet.Height*.43+Math.Sin(a)*radius*.56-8);
            }
            bubble.Visibility=active?Visibility.Visible:Visibility.Collapsed;
            if(active){
                double width=bubble.DesiredSize.Width;
                double bx=Library.Clamp(Center-width/2,Work.Left+3,Work.Right-width-3);
                Place(bubble,bx-left,Math.Max(1,top-81));
            }
            int ms=Sleeping?180:(walking || held || active || Animal.Floats || Badge!=null)?40:95;
            if(frames.Interval.TotalMilliseconds!=ms)frames.Interval=TimeSpan.FromMilliseconds(ms);
        }
        internal void Release(){frames.Stop();Close();}
    }
}
