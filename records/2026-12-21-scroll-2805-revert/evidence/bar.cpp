#include "record/ScrollBar.h"
#include <cstdio>
using putgd::record::ScrollBar;
int main() {
 for (QString by : {QString{}, QStringLiteral("lost")}) {
   auto s=ScrollBar::words("lost",by,"Esc");
   std::puts(s.join(" | ").toUtf8().constData());
   if(s.size()!=2 || s[1]!="Scroll back a little") return 1;
 }
#ifdef AVAIL
 if(ScrollBar::autoScrollAvailable("lost",false)||!ScrollBar::autoScrollAvailable("lost",true)||!ScrollBar::autoScrollAvailable("following",false))return 2;
#endif
 return 0;
}
