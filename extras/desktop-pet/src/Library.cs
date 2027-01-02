using System;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Collections.Generic;
using System.Globalization;
using System.Windows;
using System.Windows.Media;
using System.Windows.Media.Imaging;

namespace MergeWildPet {
    internal sealed class Animal {
        internal string Id, Chinese, English, Biome, Gait;
        internal int Anchor;
        internal double Stride, Cycle;
        internal bool Floats { get { return Anchor == 28; } }
        internal bool NapDrift { get { return Id=="dolphin" || Id=="sailfish" || Id=="orion" ||
            Id=="narwhal" || Id=="beluga" || Id=="mint"; } }
        internal int NapAnchor { get { return Id=="egret" || Id=="flamingo" ? 43 : Anchor; } }
        internal readonly string NapSheet;
        internal Animal(string line) {
            string[] f = line.Split('\t');
            Id=f[0]; Chinese=f[1]; English=f[2]; Biome=f[3]; Gait=f[4];
            Anchor=int.Parse(f[5]);
            Stride=double.Parse(f[6], CultureInfo.InvariantCulture);
            Cycle=double.Parse(f[7], CultureInfo.InvariantCulture);
            NapSheet=Id=="fennec"?"nap":"sleep/"+Id;
        }
        private readonly BitmapSource[] frames = new BitmapSource[32];
        private readonly BitmapSource[] nap = new BitmapSource[8];
        // Use the whole loop so a breathing back doesn't make the badge jump.
        private int napTop=-1;
        internal int NapTop {
            get {
                if(napTop<0){
                    var image=new FormatConvertedBitmap(Library.Pic(NapSheet),PixelFormats.Pbgra32,null,0);
                    var pixels=new int[image.PixelWidth*image.PixelHeight];
                    image.CopyPixels(pixels,image.PixelWidth*4,0);
                    napTop=Array.FindIndex(pixels,p=>p!=0)/image.PixelWidth;
                }
                return napTop;
            }
        }
        internal BitmapSource SleepFrame(int n) {
            if(nap[n]==null){
                var cut=new CroppedBitmap(Library.Pic(NapSheet),new Int32Rect(n*64,0,64,56));
                cut.Freeze();
                nap[n]=cut;
            }
            return nap[n];
        }
        internal BitmapSource Frame(int n) {
            if (frames[n] == null) {
                var cut = new CroppedBitmap(Library.Pic("animals/"+Id),new Int32Rect((n%16)*64,(n/16)*56,64,56));
                cut.Freeze();
                frames[n]=cut;
            }
            return frames[n];
        }
    }

    internal static class Library {
        internal static Stream Open(string name) {
            var s=Assembly.GetExecutingAssembly().GetManifestResourceStream(name);
            if(s==null)throw new FileNotFoundException(name);
            return s;
        }
        internal static string Text(string name) {
            using(var r=new StreamReader(Open(name)))return r.ReadToEnd();
        }
        static readonly Dictionary<string,BitmapSource> pictures=new Dictionary<string,BitmapSource>();
        internal static BitmapSource Pic(string id) {
            BitmapSource result;
            if(pictures.TryGetValue(id,out result))return result;
            using(var stream=Open(id+".png")){
                result=BitmapDecoder.Create(stream,BitmapCreateOptions.PreservePixelFormat,BitmapCacheOption.OnLoad).Frames[0];
                result.Freeze();
                pictures.Add(id,result);
                return result;
            }
        }
        internal static readonly Animal[] Animals=Text("animals.tsv").Split(new[]{'\r','\n'},StringSplitOptions.RemoveEmptyEntries)
            .Select(row=>new Animal(row)).ToArray();
        internal static Animal Find(string id) { return Animals.FirstOrDefault(a=>a.Id==id)??Animals.First(a=>a.Id=="fennec"); }
        internal static readonly string[] Zones={"desert","rainforest","savanna","wetland","lagoon","arctic","abyss","twilight","lotus","ruins"};
        internal static readonly string[] Names={"落日沙漠","雾瀑雨林","金色草原","霞光湿地","珊瑚浅湾","极光冰海","深海晶洞","落日沉船","夏日荷塘","水下遗迹"};
        internal static string Theme(Animal a) { return Names[Array.IndexOf(Zones,a.Biome)]; }
        internal static readonly string[] Kinds={"running","failure","success","approved","merged","issue"};
        internal static readonly string[] Labels={"CI 运行中","CI 失败","CI 通过","PR 获批","PR 已合并","新 Issue"};
        internal static readonly string[] Samples={"沙漏转起来了，正在构建","构建没通过，红旗报到！","所有检查通过！","收到一封批准信","合并成功，撒花！","有个新问题等你看看"};
        internal static double Clamp(double v,double min,double max) { return Math.Max(min,Math.Min(max,v)); }
    }

    // Only appearance, placement and public repository names persist.
    // The network switch is never saved.
    internal sealed class Prefs {
        internal string Pet="fennec", Repo="", Branch="";
        internal int Size=2;
        internal double X=double.NaN,Y=double.NaN;
        internal bool Roam=true, Top=true;
        internal static readonly string Folder=Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData),"MergeWildPet");
        static readonly string file=Path.Combine(Folder,"settings.txt");
        internal static Prefs Load(){
            var p=new Prefs();
            try {
                if(!File.Exists(file)||new FileInfo(file).Length>4096)return p;
                var f=File.ReadAllLines(file);
                if(f.Length<8)return p;
                p.Pet=Library.Find(f[0]).Id;
                p.Size=(int)Library.Clamp(int.Parse(f[1]),1,4);
                p.Roam=f[2]=="1";p.Top=f[3]=="1";
                p.X=double.Parse(f[4],CultureInfo.InvariantCulture);p.Y=double.Parse(f[5],CultureInfo.InvariantCulture);
                if(RepoMonitor.ValidRepo(f[6]))p.Repo=f[6];
                if(RepoMonitor.ValidBranch(f[7]))p.Branch=f[7];
            }catch(Exception){return new Prefs();}
            return p;
        }
        internal bool Save(){
            if(Program.Testing)return true;
            try {
                Directory.CreateDirectory(Folder);
                File.WriteAllLines(file,new[]{Pet,Size.ToString(),Roam?"1":"0",Top?"1":"0",
                    X.ToString(CultureInfo.InvariantCulture),Y.ToString(CultureInfo.InvariantCulture),Repo,Branch});
                return true;
            }catch(IOException){return false;}catch(UnauthorizedAccessException){return false;}
        }
    }
}
