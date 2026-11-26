'use client';
import {Fragment} from 'react';

/** Only genuine HTTPS YouTube video URLs may become embedded players. */
export function youtubeVideoURL(value:string):string|null{
 try{
  const url=new URL(value);
  if(url.protocol!=='https:'||url.username||url.password||url.port)return null;
  const host=url.hostname.toLowerCase();
  let id:string|null=null;
  if(host==='youtu.be')id=url.pathname.slice(1);
  else if(['youtube.com','www.youtube.com','m.youtube.com'].includes(host)){
   if(url.pathname==='/watch')id=url.searchParams.get('v');
   else id=url.pathname.match(/^\/(?:embed|shorts)\/([A-Za-z0-9_-]{11})\/?$/)?.[1]||null;
  }
  return id&&/^[A-Za-z0-9_-]{11}$/.test(id)?'https://www.youtube.com/watch?v='+id:null;
 }catch{return null;}
}
export function YouTubePlayer({url,title='Lesson video'}:{url:string;title?:string}){
 const canonical=youtubeVideoURL(url);
 if(!canonical)return null;
 const id=new URL(canonical).searchParams.get('v');
 return <figure className="lesson-video"><figcaption>{title}</figcaption><iframe title={title+' — YouTube player'} src={'https://www.youtube.com/embed/'+id+'?playsinline=1&rel=0'} loading="lazy" referrerPolicy="strict-origin-when-cross-origin" allow="encrypted-media; picture-in-picture; fullscreen" allowFullScreen/><small>Play, pause or expand the video here. If the owner has disabled embedded playback, ask your teacher for another video.</small></figure>;
}
export default function LessonBody({text}:{text:string}){
 let index=0;
 return <div className="reader-body lesson-body" data-no-translate style={{whiteSpace:'pre-wrap',overflowWrap:'anywhere'}}>{text.split(/(https?:\/\/[^\s<>]+)/g).map((part,i)=>{
  const candidate=part.replace(/[.,;!?)+]+$/,'');
  const video=youtubeVideoURL(candidate);
  return video?<Fragment key={i}><YouTubePlayer url={video} title={'Lesson video '+(++index)}/>{part.slice(candidate.length)}</Fragment>:<Fragment key={i}>{part}</Fragment>;
 })}</div>;
}
