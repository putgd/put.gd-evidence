#define main oldSuite
#include "tests/unit/test_scroll_fractional.cpp"
#undef main
#include <ft2build.h>
#include FT_FREETYPE_H
#include <cstdlib>
#include <cassert>
FracPage textpage(int n,int length) {
  FT_Library ft;FT_Face face;
  assert(!FT_Init_FreeType(&ft));
  assert(!FT_New_Face(ft,"/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",0,&face));
  assert(!FT_Set_Pixel_Sizes(face,0,16));
  FracPage p; p.w=800;p.num=n;p.den=4;p.logicalRows=length;
  p.rows.assign(size_t(length)*3200,255);
  const char* words[]={"window","the","brown","inside","of","paper","and","lantern","path","to","after","water","bridge","as","through","paperwork","twelve","cloud","field","review","would","find","light","slowly","silver","two","and","bring","a","page","to","home"};
  for(int j=0;j*23+22<length;j++){
    int pen=13;int width=3200/n-15-int(mix(j)%100);
    for(int k=0;pen<width;++k){
      std::string word=std::string(words[mix(131*j+k)%32])+" ";
      if(pen+int(word.size())*9>=width)break;
      for(unsigned char c:word){
        assert(!FT_Load_Char(face,c,FT_LOAD_RENDER));auto g=face->glyph; auto &b=g->bitmap;
        for(unsigned y=0;y<b.rows;y++)for(unsigned x=0;x<b.width;x++){
          int lx=pen+g->bitmap_left+x,ly=j*23+18-g->bitmap_top+y;
          for(int xx=(lx*n+3)/4;xx<((lx+1)*n+3)/4&&xx<800;xx++){
            auto *dest=p.rows.data()+3200*ly+xx*4;
            dest[0]=dest[1]=dest[2]=255-(b.buffer[y*b.pitch+x]*222+127)/255;
          }
        }
        pen+=g->advance.x/64;
      }
    }
  }
  FT_Done_Face(face);FT_Done_FreeType(ft);return p;
}
int main(int argc,char**argv){
 int n=atoi(argv[1]),kind=atoi(argv[2]),w=atoi(argv[3]),len=atoi(argv[4]);double rate=atof(argv[5]);
 auto p=(kind==1||kind==2)?textpage(n,1300+int(len*rate)):makeFracPage(kind==3?Content::LabelsOnly:Content::GtkRuler,800,40+int(len*rate/40),n,4);
 Buf prev;
 for(int i=0;i<=len;i++){
   int s=400+scrollAfter(i,rate);Buf b=p.frame(s,800);
   if(w)stillPanel(b,w);
   if(kind==2&&i%4==1){
     for(int y=100;y<180;y++)memcpy(b.px.data()+y*3200+800,prev.px.data()+y*3200+800,1600);
   }
   fwrite(b.px.data(),1,b.px.size(),stdout);prev=std::move(b);
 }
}
