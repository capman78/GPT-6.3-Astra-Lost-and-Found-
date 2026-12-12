void main(){
 ivec2 xy=ivec2(gl_FragCoord.xy);ivec2 dim=textureSize(src,0);
 float v;
 if(xy.y<dim.y)v=.0627451+dot(texelFetch(src,xy,0).rgb,vec3(.182586,.614231,.062007));
 else{
 int i=(xy.y-dim.y)*dim.x+xy.x;
 int size=dim.x*dim.y/4;
 int j=i%size;
 vec2 c=vec2(j%(dim.x/2),j/(dim.x/2))*2.+1.;
 vec3 col=texture(src,c/vec2(dim)).rgb;
 v=.50196+dot(col,i<size?vec3(-.100644,-.338572,.439216):vec3(.439216,-.398942,-.040274));
 }
 result=vec4(v,0.,0.,1.);
}
