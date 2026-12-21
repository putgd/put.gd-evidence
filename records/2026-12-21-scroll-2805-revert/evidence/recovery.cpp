#define main oldTests
#include "tests/unit/test_scroll_fractional.cpp"
#undef main
int main(int argc,char **argv) {
 int n=std::atoi(argv[1]),mode=std::atoi(argv[2]);
 auto page=makeFracPage(Content::GtkRuler,800,200,n,4);
 std::vector<int> at{400,420,5000,5037,5074,5111};
 if (mode==1) for(int i=0;i<4;++i) at.push_back(420);
 if (mode==2) for(int i=459;i>=419;--i) at.push_back(i);
 for(int i:at){auto f=page.frame(i,800);fwrite(f.px.data(),1,2560000,stdout);}
}
