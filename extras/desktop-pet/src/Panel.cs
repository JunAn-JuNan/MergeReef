using System;
using System.Collections.Generic;
using System.Linq;
using System.Windows;
using System.Windows.Controls;
using System.Windows.Controls.Primitives;
using System.Windows.Markup;
using System.Windows.Media;
using System.Windows.Threading;
using System.Windows.Input;

namespace MergeWildPet {
    internal sealed class PanelView {
        internal readonly Window Form;
        readonly Companion pet;
        readonly Prefs prefs;
        readonly Random rng=new Random();
        readonly DispatcherTimer animate=new DispatcherTimer();
        readonly ComboBox themes,history;
        readonly TextBox query;
        readonly UniformGrid roster,sizes;
        readonly Brush ink=Paint("#123247"),mint=Paint("#C8F5E3"),green=Paint("#08776D"),pale=Paint("#EEF3EC");
        int tick;
        internal Action ToggleWatch,HidePet,Quit;
        internal bool AllowClose;
        static Brush Paint(string color){return (Brush)new BrushConverter().ConvertFromString(color);}
        internal T UI<T>(string id) where T:class {return (T)Form.FindName(id);}
        internal Button Btn(string id){return UI<Button>(id);}
        internal string Repository {get{return UI<TextBox>("Repo").Text.Trim();}}
        internal string Branch {get{return UI<TextBox>("Branch").Text.Trim();}}
        internal PanelView(Companion pet,Prefs prefs){
            this.pet=pet;this.prefs=prefs;
            Form=(Window)XamlReader.Parse(Library.Text("Panel.xaml"));
            Form.Icon=Library.Pic("fox");
            UI<Image>("Logo").Source=Library.Pic("fox");
            Form.Closing+=(s,e)=>{if(!AllowClose){e.Cancel=true;Form.Hide();}};
            Form.IsVisibleChanged+=(s,e)=>{
                pet.InPanel=Form.IsVisible;
                if(Form.IsVisible)animate.Start();else animate.Stop();
            };
            Form.PreviewKeyDown+=(s,e)=>{if(e.Key==Key.Escape)Form.Hide();};
            UI<Grid>("TitleArea").MouseLeftButtonDown+=(s,e)=>Form.DragMove();
            Btn("Dismiss").Click+=(s,e)=>Form.Hide();
            Btn("HidePet").Click+=(s,e)=>HidePet();
            Btn("ExitPet").Click+=(s,e)=>Quit();
            Btn("PetsTab").Click+=(s,e)=>Tab(false);
            Btn("GitTab").Click+=(s,e)=>Tab(true);
            query=UI<TextBox>("Query");themes=UI<ComboBox>("Themes");
            history=UI<ComboBox>("History");
            roster=UI<UniformGrid>("Roster");sizes=UI<UniformGrid>("Sizes");
            themes.Items.Add("全部 · "+Library.Animals.Length);
            foreach(var name in Library.Names)themes.Items.Add(name);
            themes.SelectedIndex=0;
            themes.SelectionChanged+=(s,e)=>Populate();
            query.TextChanged+=(s,e)=>Populate();
            string[] labels={"迷你","标准","大号","超大"};
            for(int i=0;i<4;i++){
                int n=i+1;
                var b=new Button{Content=labels[i],Margin=new Thickness(2,0,0,0)};
                b.Click+=(s,e)=>{prefs.Size=n;pet.Select(prefs.Pet);Save();Sync();};
                sizes.Children.Add(b);
            }
            var walk=UI<CheckBox>("Walk");var pin=UI<CheckBox>("Pin");
            walk.IsChecked=prefs.Roam;pin.IsChecked=prefs.Top;
            walk.Click+=(s,e)=>{prefs.Roam=walk.IsChecked==true;pet.Wake();Save();Sync();};
            pin.Click+=(s,e)=>{pet.Topmost=prefs.Top=pin.IsChecked==true;Save();};
            Btn("Reset").Click+=(s,e)=>{pet.Recenter();Place();Sync();};
            Btn("Nap").Click+=(s,e)=>{if(pet.Sleeping)pet.Wake();else pet.Nap();Sync();};
            Btn("Feed").Content=Caption("snack","喂一口");
            Btn("Feed").Click+=(s,e)=>pet.Feed();
            Btn("Random").Content=Caption("star","换一只");
            Btn("Random").Click+=(s,e)=>{
                var choices=roster.Children.OfType<Button>().Select(b=>(Animal)b.Tag).Where(a=>a!=pet.Animal).ToArray();
                if(choices.Length!=0)Select(choices[rng.Next(choices.Length)]);
            };
            for(int i=0;i<Library.Kinds.Length;i++){
                int n=i;
                var b=new Button{Content=Caption(Library.Kinds[i],Library.Labels[i]),Margin=new Thickness(2),
                    Background=pale,Padding=new Thickness(2),FontSize=12};
                b.Click+=(s,e)=>Demo(n);
                UI<UniformGrid>("Samples").Children.Add(b);
            }
            UI<TextBox>("Repo").Text=String.IsNullOrEmpty(prefs.Repo)?"JunAn-JuNan/MergeWild":prefs.Repo;
            UI<TextBox>("Branch").Text=prefs.Branch;
            Btn("Watch").Click+=(s,e)=>ToggleWatch();
            Btn("OpenNotice").Click+=(s,e)=>{
                var row=history.SelectedItem as ComboBoxItem;
                if(row!=null)Program.Follow((string)row.Tag);
            };
            animate.Interval=TimeSpan.FromMilliseconds(100);
            animate.Tick+=(s,e)=>{tick=(tick+1)%144;UpdatePortrait();};
            pet.Changed+=Sync;
            SetStatus(false,"离线陪伴中 · 点击上方按钮试演");
            Populate();Tab(false);Sync();
        }
        void Save(){
            if(!prefs.Save())pet.Say("issue","偏好设置无法保存",4,null);
        }
        internal void Demo(int i){pet.Say(Library.Kinds[i],"演示 · "+Library.Samples[i],5.5,null);}
        static StackPanel Caption(string id,string text){
            var box=new StackPanel{Orientation=Orientation.Horizontal};
            var pic=new Image{Source=Library.Pic(id),Width=23,Height=23,Margin=new Thickness(0,0,6,0)};
            RenderOptions.SetBitmapScalingMode(pic,BitmapScalingMode.NearestNeighbor);
            box.Children.Add(pic);
            box.Children.Add(new TextBlock{Text=text,VerticalAlignment=VerticalAlignment.Center});
            return box;
        }
        void Mark(Button b,bool selected){
            b.Background=selected?ink:pale;b.Foreground=selected?Brushes.White:ink;
            b.BorderBrush=selected?ink:Brushes.Transparent;
        }
        internal void Tab(bool github){
            UI<StackPanel>("PetsView").Visibility=github?Visibility.Collapsed:Visibility.Visible;
            UI<StackPanel>("GitView").Visibility=github?Visibility.Visible:Visibility.Collapsed;
            Mark(Btn("PetsTab"),!github);Mark(Btn("GitTab"),github);
        }
        void Populate(){
            int zone=themes.SelectedIndex-1;
            string filter=query.Text.Trim();
            UI<TextBlock>("SearchHint").Visibility=query.Text.Length==0?Visibility.Visible:Visibility.Hidden;
            roster.Children.Clear();
            foreach(var a in Library.Animals.OrderByDescending(a=>a==pet.Animal)){
                if(zone>=0 && a.Biome!=Library.Zones[zone])continue;
                if((a.Id+" "+a.Chinese+" "+a.English).IndexOf(filter,StringComparison.OrdinalIgnoreCase)<0)continue;
                var b=new Button{Tag=a,ToolTip=a.Chinese+" · "+a.English+" / "+a.Id,
                    Margin=new Thickness(2),Padding=new Thickness(0),Height=76};
                var stack=new StackPanel();
                var sprite=new Image{Source=a.Frame(0),Width=55,Height=48};
                RenderOptions.SetBitmapScalingMode(sprite,BitmapScalingMode.NearestNeighbor);
                stack.Children.Add(sprite);
                stack.Children.Add(new TextBlock{Text=a.Chinese,FontSize=11,TextAlignment=TextAlignment.Center,
                    FontWeight=FontWeights.Normal,TextTrimming=TextTrimming.CharacterEllipsis,MaxWidth=68});
                b.Content=stack;b.Click+=(s,e)=>Select((Animal)b.Tag);
                roster.Children.Add(b);
            }
            UI<TextBlock>("NoMatch").Visibility=roster.Children.Count==0?Visibility.Visible:Visibility.Collapsed;
            UI<ScrollViewer>("RosterScroll").ScrollToTop();
            MarkAnimals();
        }
        void MarkAnimals(){
            foreach(Button b in roster.Children){
                bool yes=b.Tag==pet.Animal;
                b.Background=yes?mint:pale;
                b.BorderBrush=yes?green:Brushes.Transparent;
            }
            Btn("Random").IsEnabled=roster.Children.OfType<Button>().Any(b=>b.Tag!=pet.Animal);
        }
        internal void Select(Animal a){
            pet.Select(a.Id);
            pet.Say("heart","我是"+a.Chinese+"，请多关照！",3,null);
            Save();Sync();
        }
        void UpdatePortrait(){
            UI<Image>("Portrait").Source=pet.Sleeping?pet.Animal.SleepFrame(tick/28.8%1):pet.Animal.Frame(tick%16);
        }
        static ImageBrush Scene(string biome){
            var group=new DrawingGroup();
            foreach(var suffix in new[]{"","-middle","-near","-edge"}){
                var layer=Library.Pic("scenes/"+biome+suffix);
                group.Children.Add(new ImageDrawing(layer,new Rect(0,0,layer.PixelWidth,layer.PixelHeight)));
            }
            group.Freeze();
            return new ImageBrush(new DrawingImage(group)){Stretch=Stretch.UniformToFill,AlignmentY=AlignmentY.Bottom};
        }
        internal void Sync(){
            var a=pet.Animal;
            UI<TextBlock>("Biome").Text=Library.Theme(a);
            UI<TextBlock>("PetName").Text=a.Chinese;
            UI<TextBlock>("English").Text=a.English;
            UpdatePortrait();
            UI<Border>("Hero").Background=Scene(a.Biome);
            Btn("Nap").Content=Caption(pet.Sleeping?"star" : "sleep",pet.Sleeping?"叫醒":"小睡");
            for(int i=0;i<4;i++)Mark((Button)sizes.Children[i],prefs.Size==i+1);
            MarkAnimals();
        }
        internal void SetStatus(bool running,string text){
            UI<TextBox>("Repo").IsEnabled=UI<TextBox>("Branch").IsEnabled=!running;
            Btn("Watch").Content=running?"停止关注":"开始关注";
            Btn("GitTab").Content=running?"GitHub 提醒 · 已开启":"GitHub 提醒";
            UI<TextBlock>("Status").Text=text;
            if(!running){
                history.Items.Clear();
                history.Visibility=Btn("OpenNotice").Visibility=Visibility.Collapsed;
            }
        }
        internal void AddHistory(Notice n){
            history.Items.Insert(0,new ComboBoxItem{Content=DateTime.Now.ToString("HH:mm")+"  "+n.Text,Tag=n.Url});
            while(history.Items.Count>20)history.Items.RemoveAt(history.Items.Count-1);
            history.SelectedIndex=0;
            history.Visibility=Btn("OpenNotice").Visibility=Visibility.Visible;
        }
        internal void Place(){
            Rect r=pet.Work;
            Form.Height=Math.Min(625,r.Height-10);Form.Width=Math.Min(448,r.Width-10);
            double gap=pet.Width/2+8;
            double left=pet.Center-Form.Width-gap;
            if(left<r.Left)left=pet.Center+gap;
            Form.Left=Library.Clamp(left,r.Left,r.Right-Form.Width);
            Form.Top=Library.Clamp(pet.Floor-Form.Height,r.Top,r.Bottom-Form.Height);
        }
        internal void Show(){
            if(!Form.IsVisible){Place();Form.Show();}
            Form.Activate();
        }
    }
}
