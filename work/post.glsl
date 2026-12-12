uniform vec4 d;
uniform vec2 e;
float noise(vec2 p){vec3 q=fract(vec3(p.xyx)*.1031);q+=dot(q,q.yzx+33.33);return fract((q.x+q.y)*q.z);}
void main(){
 vec2 q=uv-.5;
 float a=noise(vec2(floor(uv.y*66.),floor(d.x*35.)));
 float k=noise(vec2(floor(uv.y*210.),floor(d.x*46.)));
 vec2 p=uv+vec2((step(.66,a)*(a-.84)*.61+step(.75,k)*.011)*d.y,0.);
 vec2 h=q*(.00062+dot(q,q)*.0021)+vec2(.012*d.y*(.4+a),0.);
 vec3 c=textureLod(src,p,0.).rgb;
 c.r=textureLod(src,p+h,0.).r;c.b=textureLod(src,p-h,0.).b;
 vec3 glow=vec3(0.);
 for(int i=2;i<7;i++){
  float n=float(i);
  vec2 u=exp2(n)*vec2(.00022,.00039);
  vec3 f=(textureLod(src,p+u,n).rgb+textureLod(src,p-u,n).rgb+textureLod(src,p+vec2(u.x,-u.y),n).rgb+textureLod(src,p-vec2(u.x,-u.y),n).rgb)*.25;
  glow+=max(vec3(0.),f-.08)*(.18+.022*n);
 }
 c+=glow*e.x*(1.-c*.82);
 c*=1.-.52*dot(q,q); c=clamp(c*1.043-.009,0.,1.);
 float grain=noise(gl_FragCoord.xy+floor(d.x*24.)*15.)-.5;
 float z=sin((uv.x+uv.y*.55)*1460.)*sin((uv.y-uv.x*.55)*760.);
 c+=grain*(.028+e.y*.045)+z*e.y*.044;
 c+=step(.945,a)*d.y*.35*vec3(.2,.9,1.);
 c=mix(c,vec3(.91,.99,1.),d.z);
 result=vec4(c*d.w,1.);
}
