#include <QSaveFile>
#include <QFile>
#include <QDebug>
#include <csignal>
#include <sys/resource.h>
int main(){
 std::signal(SIGXFSZ,SIG_IGN);rlimit l{};getrlimit(RLIMIT_FSIZE,&l);l.rlim_cur=1024;setrlimit(RLIMIT_FSIZE,&l);
 for(bool flush:{false,true}){
  {rlimit m=l;m.rlim_cur=l.rlim_max;setrlimit(RLIMIT_FSIZE,&m);QFile f("t.json");f.open(QIODevice::WriteOnly);f.write("old settings");f.close();setrlimit(RLIMIT_FSIZE,&l);}
  QSaveFile o("t.json");o.setDirectWriteFallback(false);const bool open=o.open(QIODevice::WriteOnly);const auto n=o.write(QByteArray(5000,'x'));const bool flushed=flush?o.flush():true;const bool ok=flushed&&o.commit();
  QFile f("t.json");f.open(QIODevice::ReadOnly);qInfo()<<qVersion()<<"flush first"<<flush<<"open"<<open<<"written"<<n<<"flushed"<<flushed<<"commit"<<ok<<"file size now"<<f.size();
 }
}
