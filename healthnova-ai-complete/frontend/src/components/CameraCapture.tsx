import {useEffect,useRef,useState} from 'react';
export default function CameraCapture({onFile}:{onFile:(f:File)=>void}){const ref=useRef<HTMLVideoElement>(null);const [stream,S]=useState<MediaStream|null>(null);const [err,E]=useState('');
async function start(){try{const s=await navigator.mediaDevices.getUserMedia({video:{facingMode:'environment'}});S(s);if(ref.current)ref.current.srcObject=s;E('')}catch{E('Camera permission/device unavailable. Use upload instead.')}}
function snap(){if(!ref.current)return;const c=document.createElement('canvas');c.width=ref.current.videoWidth;c.height=ref.current.videoHeight;c.getContext('2d')?.drawImage(ref.current,0,0);c.toBlob(b=>b&&onFile(new File([b],'capture.jpg',{type:'image/jpeg'})),'image/jpeg')}
useEffect(()=>()=>stream?.getTracks().forEach(t=>t.stop()),[stream]);
return <div className="panel"><h3>Camera scan</h3><video ref={ref} autoPlay playsInline className="camera"/><button onClick={start}>Start camera</button><button disabled={!stream} onClick={snap}>Capture</button><button onClick={()=>stream?.getTracks().forEach(t=>t.stop())}>Stop</button>{err&&<p>{err}</p>}</div>}
