const BASE=import.meta.env.VITE_API_BASE_URL||'http://localhost:8000';
export async function api<T>(path:string,token?:string,init:RequestInit={}):Promise<T>{
 const r=await fetch(BASE+path,{...init,headers:{'Content-Type':'application/json',...(token?{Authorization:`Bearer ${token}`}:{})}});
 const d=await r.json().catch(()=>({}));if(!r.ok)throw new Error(d.detail||`HTTP ${r.status}`);return d as T;
}
export async function token(){if(! (await import('./supabase')).supabase)return undefined;const {supabase}=await import('./supabase');const {data}=await supabase!.auth.getSession();return data.session?.access_token;}
