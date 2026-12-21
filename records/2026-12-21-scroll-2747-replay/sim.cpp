#include "record/ScrollSession.h"
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <sys/mman.h>
#include <fcntl.h>
#include <unistd.h>
using namespace putgd::record;
using namespace putgd::scroll;
struct Replay: RunInjector,RunFrames,RunClock,SessionCanvas {
 MemoryCanvas c{800};int limit=0,pos=0,target=0,mode=0,paint=-1;long long t=0,next=0;uint8_t* rows=nullptr;
 std::atomic<bool> stop{false},discard{false};
 int64_t nowMs()override{return t;}
 void sleepMs(int n)override{t+=n;}
 bool movePointer(int,int)override{return true;}
 bool scroll(int n)override{
   target=std::clamp(target+n,0,limit);next=t+40;paint=0;
   printf("wheel %d -> %d\n",n,target);return true;
 }
 std::optional<RunFrame> freshFrame(int)override{
   return RunFrame{{rows+2560000LL*pos,800,800,3200},t};
 }
 std::optional<RunFrame> nextFrame(int ms)override{
   t+=ms;
   if(t>180000)stop=true;
   if(t<next)return {};
   if(paint<0){paint=1;next=t+(mode?40:700);return freshFrame(0);}
   if(!mode){
     if(pos>=limit){stop=true;return {};}
     pos++;next=t+700;return freshFrame(0);
   }
   if(pos!=target){pos+=(mode==2)?target-pos:(pos<target?1:-1);next=t+40;paint=1;return freshFrame(0);}
   if(paint<2){paint++;next=t+40;return freshFrame(0);}
   return {};
 }
 void clear() override {c=MemoryCanvas(800);}
 long long top()const override{return c.top();}
 long long bottom()const override{return c.bottom();}
 bool readRow(long long y,uint8_t*p)const override{return c.readRow(y,p);}
 void writeSpan(long long y,int a,int b,const uint8_t*p)override{c.writeSpan(y,a,b,p);}
};
int main(int argc,char**argv) {
 Replay s; int num=atoi(argv[1]); s.limit=atoi(argv[2]);s.mode=atoi(argv[3]);int fd=open(argv[4],O_RDONLY);
 if(fd<0 || lseek(fd,0,SEEK_END)<(s.limit+1)*2560000LL)return 2;
 s.rows=(uint8_t*)mmap(nullptr,(s.limit+1)*2560000LL,PROT_READ,MAP_PRIVATE,fd,0);if(s.rows==MAP_FAILED)return 3;
 SessionOptions o; o.autoScroll=s.mode!=0;o.tracker.maxOutputRows=30000;
 o.pointer=true;o.away=RunPoint{840,400};o.entryInset=12*num;
#ifndef OLD
 o.tracker.scale=num/4.;
#endif
 o.onFrame=[&](const TrackResult&r,const TrackerHint&h,int64_t){
 printf("frame %d %s pos=%lld hinted=%d offset=%d unc=%d notch=%d sent=%d state=%s kept=%d\n",s.pos,putgd::scroll::toString(r.status),r.position,h.known,h.offset,h.uncertainty,h.notchPixels,h.sentNotches,putgd::scroll::toString(r.state),r.hintsKept);
 };
 o.onProgress=[&](const SessionProgress&p){printf("progress state=%s paused=%s steps=%d skipped=%d\n",putgd::record::toString(p.state),putgd::record::toString(p.pausedBy),p.steps,p.skipped);if(p.pausedBy!=HandBack::None){printf("handback %s\n",putgd::record::toString(p.pausedBy));s.stop=true;}};
 ScrollSession session(s,s,s,s,o);
 auto end=session.run(s.stop,s.discard);auto z=session.stats();
 printf("end=%s height=%lld top=%lld last=%d steps=%d notches=%d placed=%d still=%d skip=%d recovered=%d lost=%d reached=%d cap=%d handbacks=%d hidden=%lld blank=%d\n",putgd::record::toString(end),z.bottom-z.top,z.top,s.pos,z.steps,z.notches,z.placed,z.noMovement,z.skipped,z.recovered,z.endedLost,z.reachedEnd,z.capReached,z.handBacks,z.hiddenRows,z.endBlank);
 if(argc>5){auto file=fopen(argv[5],"wb");std::vector<uint8_t> row(3200);for(auto y=z.top;y<z.bottom;y++){if(!s.readRow(y,row.data()))return 5;fwrite(row.data(),1,3200,file);}fclose(file);}
}
