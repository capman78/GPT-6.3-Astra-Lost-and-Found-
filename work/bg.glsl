uniform vec4 data,sound;
uniform vec2 ctr;
uniform vec3 tint;
uniform int mode;
#define time data.x
#define beat data.y
#define v data.z
#define pulse sound.x
#define low sound.y
#define high sound.z
const float pi=3.14159265;
const vec3 ice=vec3(.12,.89,1.),rose=vec3(1.,.04,.32);
float hash(vec2 p){
 vec3 a=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
 a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);
}
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,s,-s,c);}
float noise(vec2 p){
 vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
 return mix(mix(hash(i),hash(i+vec2(1,0)),f.x),mix(hash(i+vec2(0,1)),hash(i+1.),f.x),f.y);}
float fb(vec2 p){
 float n=0.,a=.5;
 for(int i=0;i<6;i++){n+=a*noise(p);p=mat2(1.61,1.29,-1.29,1.61)*p+19.4;a*=.5;}return n;}
float spark(vec2 p,float t,float density){
 vec2 i=floor(p);float k=hash(i);
 vec2 u=fract(p)-.08-.84*vec2(hash(i+2.),hash(i-41.));
 float d=dot(u,u);
 float s=.0015+.003*pow(k,11.);
 return step(density,k)*(.67+.33*sin(97.*k+t*(2.+k)))*(s/(d+.32*s))*smoothstep(.13,.0,d);
}
vec3 sky(vec2 p,float t){
 float fog=fb(p*2.+3.4+.09*t);
 vec2 q=vec2(p.x*.9+t*.015,2.1*p.y+fog*.83+.25*sin(p.x*4.+.1*t));
 float n=fb(q*2.35+t*.015);
 float a=smoothstep(.33,.92,n)*exp(-2.6*abs(q.y-.47));
 float m=fb(q*10.+n*3.);
 vec3 c=mix(vec3(.20,.09,.5),tint,.55+.43*sin(q.x*3.+m*4.));
 return a*c*(1.3*m+n*.4)+tint*.3*pow(fog,5.);
}
void main(){
 vec2 p=rot(data.w)*((uv-ctr)*vec2(1.777777,1.));
 float r=max(.0001,length(p)),a=atan(p.y,p.x);
 float t=time;vec3 c=vec3(.011,.017,.036);
 if(mode==7)c=tint;
 else if(mode==8)c=vec3(.006,.009,.015);
 else if(mode==3){
 // travel through a field of staggered architectural ribs
 float z=1./r;float t0=v;
 float h=z*1.6+t0;
 vec2 q=vec2(a*8./pi,h);
 float rib=fract(h);
 float k=hash(vec2(floor(q.x),floor(h)));
 vec2 d=abs(fract(q)-.5);
 float mask=1.-smoothstep(.48,.5,max(d.x,d.y));
 c+=mix(tint,rose,step(.81,k))*(.15*k*k+.8*step(.93,k))*mask*smoothstep(.05,.32,r);
 c+=tint*(.0008/(.002+abs(sin(h*pi)))*6.+.003/(.01+abs(sin(32.*a))))*smoothstep(.08,.42,r);
 c+=tint*(.05+.5*exp(-r*6.))*(.8+low*.6);
 c+=mix(tint,vec3(1.),.4)*.006/(r+.003);
 }else if(mode==4||mode==2){
 float y=abs(p.y),w=.085/(.002+y);vec2 q=vec2(w*p.x,w);
 vec2 s=vec2(p.x,-y);
 if(mode==2&&p.y>0.){
  float h=noise(vec2(26.*q.x+t*.5,280.*log(y+.003)-t*3.));
  s+=vec2(.032,.18)*h*vec2(1.,y+.12);
  s.y+=.016*cos(h*21.);
 }
 float k=max(.0,.045/(.05+y));
 c+=k*(.52*tint+vec3(.05,.03,.06));
 c+=vec3(.09,.09,.25)*exp(-y*4.);
 c+=sky(s*1.35,t*.32)*.9;
 float sp=spark(s*38.+t*.065,t,.37)+spark(s*92.-t*.1,t,.64)*.76;
 c+=sp*vec3(.72,.86,1.);
 if(mode==4){
  if(p.y>0.){
   vec2 l=abs(fract(q*vec2(8.,2.)+vec2(0.,-v))-.5);
   vec2 aa=fwidth(q*vec2(8.,2.));
   float grid=1.-min(smoothstep(.0,aa.x*1.6,l.x),smoothstep(.0,aa.y*1.6,l.y));
   c=vec3(.03,.035,.13)+tint*(.26*k+grid*min(1.,y*4.));
  }else{
   for(int j=1;j<=3;j++){
    float l=float(j);
    float X=(p.x+.065*v*l)*(54.-12.*l);
    float H=hash(vec2(floor(X),l));
    float rh=.014+H*H*.24*(1.-l*.24)*min(1.,abs(p.x)*2.8+.4);
    if(y<rh){
     float win=hash(vec2(floor(X*6.),floor(y*210.)));
     c=vec3(.026,.017,.081)+tint*.06*(3.-l)+(.8*step(fract(X),.037)+step(.84,win)*.29*step(.42,fract(y*210.)))*mix(rose,tint,H);
    }
   }
  }
 }else{
  float rad=length((s-vec2(.0,-.16))*vec2(1.,1.));
  c+=vec3(.79,.82,1.)*(.0025/(rad+.001)+.009/(abs(rad-.152)+.006));
  if(rad<.152)c=mix(vec3(.83,.87,1.),tint,rad*3.)*(.86+fb(s*26)*.14);
  if(p.y>0.)c*=vec3(.48,.62,.87)*(.54+.8*noise(q*vec2(65.,471.)+t*.5));
 }
 c+=vec3(.35,.55,.8)*.002/(y+.002);
 }else{
 if(mode==1)c+=sky(p,t*.32)*(.62+.6*v)+tint*.12*exp(-4.*r);
 if(mode==0)c+=tint*exp(-5.*r)*v;
 if(mode==5){
 float ang=a+r*(5.+2.*cos(t))-.6*t;
 vec2 q=vec2(r*4.6,-t*.42)+vec2(sin(ang),cos(ang));
 float f=fb(q*1.7);float g=fb(q*2.5+f*.8);
 float dust=smoothstep(.15,.88,f)*(.5+2.*g);
 vec3 col=mix(tint,rose,clamp(sin(ang*2.+r*12.+g)*.57+.32,0.,1.));
 c+=col*dust*.32;
 float l=abs(r-.29-.17*sin(ang*3.-t));
 c+=col*(.008/(l+.007)+.012/(r+.005))*(dust+.17)*(1.+low);
 }
 if(mode==5||mode==6||mode==1){
 float X=(a/pi+1.)*652.;float k=hash(vec2(floor(X),4.7));
 float u=fract(r*(3.+k*2.)-v*.46+k*133.);
 float h=pow(u,24.-high*15.)*pow(k,4.)*smoothstep(.0,.38,r);
 h*=.18+.82*step(.65,fract(X));
 c+=mix(tint,vec3(1.),k)*h*(mode==1?.29:1.5);
 if(mode==6)c+=mix(tint,vec3(1.),.65)*(.042/(r+.04))*(1.+.9*low);
 }
 for(int i=0;i<3;i++){
  float j=float(i);vec2 q=p*(20.+27.*j);
  if(mode==5||mode==6)q*=1.+fract(j*.34-v*.11);
  float s=spark(q+vec2(.43,.21)*t*(.2+j*.27)+12.1*j,t,.81-.157*j);
  c+=mix(vec3(1.,.86,.76),tint,j*.38)*s*((mode==0?.22:.77)+high*.31);
 }
 }
 vec4 fg=texture(src,uv);
 result=vec4(fg.rgb+c*(1.-fg.a),1.);
}
