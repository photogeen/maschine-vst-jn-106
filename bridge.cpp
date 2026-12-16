#include "upstream/vst/engine.cpp"
extern "C" {
void* jn_new(){return create(nullptr);}
void jn_drop(void* p){destroy(p);}
void jn_rate(void* p,double rate){static_cast<Inst*>(p)->dsp.Reset(rate,128);}
void jn_set(void* p,int i,float x){if(i>=0 && i<NP)static_cast<Inst*>(p)->set(i,x);}
void jn_midi(void* p,const uint8_t *m){midi(p,m,3);}
void jn_song(void* p,double beat,double bpm,int playing){song_pos(p,beat,bpm,playing,0);}
void jn_render(void* p,float* l,float* r,int n){
 NoDenormals nd;
 auto e=static_cast<Inst*>(p);
 e->dsp.mMasterVol=e->master_vol;
 float *channels[2]={l,r};
 e->dsp.ProcessBlock(nullptr,channels,2,n);
}
}
