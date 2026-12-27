// Walking with the body: the camera picture is read on the visitor's own device (MediaPipe Pose, Apache 2.0) and only turns
// into "walk", "turn" and "stop". Nothing is recorded or sent. Version 0.10.14 is pinned because it does not report usage.
const LIB='https://cdn.jsdelivr.net/npm/@mediapipe/tasks-vision@0.10.14/',MODEL='https://storage.googleapis.com/mediapipe-models/pose_landmarker/pose_landmarker_lite/float16/1/pose_landmarker_lite.task';
export const LINES=[[11,12],[11,13],[13,15],[12,14],[14,16],[11,23],[12,24],[23,24],[23,25],[25,27],[24,26],[26,28]];
const seen=(p,v=.5)=>p&&(p.visibility??1)>v&&p.y<1.02&&p.y>-.02;
// Steps on the spot show as a swing: knees that rise in turn, hands that swing, or shoulders that bob when only they are in view
export function reader(){const waves={knee:[.13,[]],arm:[.2,[]],bob:[.05,[]]};let speed=0,turn=0,last=0;
 const beat=(name,t,v)=>{const [least,list]=waves[name];if(v===null){list.length=0;return 0;}list.push([t,v]);while(list[0][0]<t-1200)list.shift();if(t-list[0][0]<450)return 0;
  const all=list.map(q=>q[1]),lo=Math.min(...all),hi=Math.max(...all),range=hi-lo;if(range<least)return 0;const late=all.slice(-Math.max(3,Math.round(all.length*.4)));if(Math.max(...late)-Math.min(...late)<least*.55)return 0;
  const mid=(lo+hi)/2,edge=range*.14;let side=0,n=0;for(const q of all){const s=q>mid+edge?1:q<mid-edge?-1:0;if(s&&s!==side){if(side)n++;side=s;}}return n>=2?n/((t-list[0][0])/1000):0;};
 return (p,t,ratio=4/3)=>{const dt=Math.min(.2,(t-last)/1000||.03);last=t;
  if(!p||!seen(p[11])||!seen(p[12])){for(const k in waves)waves[k][1].length=0;speed=turn=0;return {seen:false,f:0,turn:0};}
  const l=p[11],r=p[12],wide=Math.max(.04,Math.hypot((l.x-r.x)*ratio,l.y-r.y)),mid=(l.y+r.y)/2,up=q=>seen(q)&&q.y<mid-wide*.25,left=up(p[15]),right=up(p[16]);
  const knees=seen(p[25],.6)&&seen(p[26],.6),hands=!left&&!right&&seen(p[15])&&seen(p[16]);
  const pace=Math.max(beat('knee',t,knees?(p[25].y-p[26].y)/wide:null),beat('arm',t,hands?(p[15].y-p[16].y)/wide:null),left||right?0:beat('bob',t,mid/wide));
  const tilt=Math.atan2(r.y-l.y,Math.abs(l.x-r.x)*ratio)*180/Math.PI,lean=Math.abs(tilt)>11?Math.sign(tilt)*Math.min(1,(Math.abs(tilt)-11)/12+.25):0,aim=left||right?Number(right)-Number(left):lean;
  const want=pace?Math.min(1,.55+Math.max(0,pace-1.6)*.14):0;speed+=(want-speed)*(1-Math.exp(-dt*(want?7:12)));turn+=(aim-turn)*(1-Math.exp(-dt*8));
  return {seen:true,f:speed<.12?0:speed,turn:Math.abs(turn)<.08?0:turn,run:pace>5.4};};}
export async function follow(video,tell){let dead=false,stream,pose,frame=0;const stop=()=>{dead=true;cancelAnimationFrame(frame);stream?.getTracks().forEach(t=>t.stop());video.srcObject=null;pose?.close();pose=null;};
 try{stream=await navigator.mediaDevices.getUserMedia({audio:false,video:{facingMode:'user',width:{ideal:640},height:{ideal:480},frameRate:{ideal:30}}});if(dead){stop();return stop;}
  video.srcObject=stream;await video.play();const V=await import(/* @vite-ignore */LIB+'vision_bundle.mjs'),files=await V.FilesetResolver.forVisionTasks(LIB+'wasm');
  const make=delegate=>V.PoseLandmarker.createFromOptions(files,{baseOptions:{modelAssetPath:MODEL,delegate},runningMode:'VIDEO',numPoses:1});try{pose=await make('GPU');}catch{pose=await make('CPU');}
  if(dead){stop();return stop;}const read=reader();let was=-1,at=0;
  const loop=now=>{if(dead)return;frame=requestAnimationFrame(loop);if(now-at<45||video.currentTime===was||video.readyState<2)return;at=now;was=video.currentTime;const p=pose.detectForVideo(video,now).landmarks[0];tell(read(p,now,video.videoWidth/video.videoHeight),p);};frame=requestAnimationFrame(loop);
 }catch(e){stop();throw e;}return stop;}
