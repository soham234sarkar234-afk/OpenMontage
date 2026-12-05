import React from "react";
import { ThreeCanvas } from "@remotion/three";
import { useVideoConfig } from "remotion";

type Props = { kind: string; frame: number; shot: number };
const M = (color: string, metalness = 0.08, roughness = 0.38) => ({color, metalness, roughness});
const Box: React.FC<{p:[number,number,number];s:[number,number,number];color:string}> = ({p,s,color}) => <mesh position={p} castShadow receiveShadow><boxGeometry args={s}/><meshStandardMaterial {...M(color)}/></mesh>;
const Cylinder: React.FC<{p:[number,number,number];r:number;h:number;color:string}> = ({p,r,h,color}) => <mesh position={p} castShadow receiveShadow><cylinderGeometry args={[r,r,h,40]}/><meshStandardMaterial {...M(color,.55,.28)}/></mesh>;
const Sphere: React.FC<{p:[number,number,number];r:number;color:string}> = ({p,r,color}) => <mesh position={p} castShadow><sphereGeometry args={[r,28,20]}/><meshStandardMaterial {...M(color,.12,.3)}/></mesh>;

const BarberChair: React.FC<{frame:number}> = ({frame}) => {
 const bob=Math.sin(frame/18)*.06;
 return <group rotation={[0,Math.sin(frame/80)*.12,0]}>
  <Cylinder p={[0,.16,0]} r={.72} h={.18} color="#B8C7D4"/>
  <Cylinder p={[0,.72,0]} r={.15} h={1.05} color="#D5E0E8"/>
  <Box p={[0,1.38,0]} s={[1.75,.32,1.2]} color="#E59B61"/>
  <Box p={[0,2.12,-.38]} s={[1.72,1.35,.3]} color="#173B59"/>
  <Box p={[-.96,1.75,0]} s={[.18,.22,1.0]} color="#AFC2D0"/>
  <Box p={[.96,1.75,0]} s={[.18,.22,1.0]} color="#AFC2D0"/>
  <Box p={[0,2.85,-.4]} s={[.62,.28,.38]} color="#F4C99D"/>
  <Sphere p={[0,3.02+bob,-.4]} r={.12} color="#0D1927"/>
 </group>;
};
const Shop: React.FC<{frame:number}> = ({frame}) => <group>
 <Box p={[0,1.7,-1.1]} s={[8,4.3,.2]} color="#173B59"/>
 <Box p={[-2.3,2.1,-.94]} s={[1.7,2.5,.12]} color="#91C4CE"/>
 <Box p={[2.2,2.0,-.94]} s={[1.9,2.2,.12]} color="#A9C7CE"/>
 <Box p={[-2.4,.75,0]} s={[1.6,1.3,1.1]} color="#E9A05E"/>
 <BarberChair frame={frame}/>
 <Cylinder p={[3.0,1.3,.1]} r={.18} h={2.5} color="#F1F0E8"/>
 <Cylinder p={[3.0,1.3,.1]} r={.22} h={2.5} color="#E85D66"/>
 <Box p={[0,-.15,0]} s={[9,.2,6]} color="#14273A"/>
</group>;
const Storefronts: React.FC = () => <group>
 {Array.from({length:7},(_,i)=>{const x=(i-3)*1.65;const h=1.4+(i%3)*.5;const colors=["#176B87","#E98B3A","#B84E79","#28856C"];return <group key={i} position={[x,0,0]}><Box p={[0,h/2,0]} s={[1.28,h,1]} color={colors[i%4]}/><Box p={[0,h+.12,0]} s={[1.42,.2,1.12]} color="#F4D9A8"/><Box p={[0,.55,.53]} s={[.68,.9,.08]} color="#10243B"/><Box p={[0,h-.25,.54]} s={[.95,.16,.07]} color="#F9F1E2"/></group>})}
 <Box p={[0,-.12,0]} s={[12,.18,3.4]} color="#25384B"/>
</group>;
const FinanceScene: React.FC<{kind:string;frame:number}> = ({kind,frame}) => {
 const values=kind==="scenarios"?[.85,1.55,2.45]:kind==="revenue"?[2.6,1.55,1]:kind==="expenses"?[2.1,1.65,1,.65]:[.8,1.25,1.7,2.2];
 const colors=["#35D5C5","#FFB84D","#F47B9D","#7F8CFF"];
 return <group rotation={[0,-.2,0]}>{values.map((v,i)=>{const x=(i-(values.length-1)/2)*1.65;const lift=Math.min(1,Math.max(0,(frame-i*8)/24));return <group key={i} position={[x,0,0]}><Box p={[0,v*lift/2,0]} s={[.95,v*lift,.95]} color={colors[i%4]}/><Box p={[0,v*lift+.05,0]} s={[1.03,.1,1.03]} color="#F6E6C8"/><Cylinder p={[0,.12,-.56]} r={.18} h={.12} color="#E6C78D"/></group>})}<Box p={[0,-.12,0]} s={[8,.18,2.6]} color="#18334A"/></group>;
};
const PhoneScene: React.FC<{frame:number;kind:string}> = ({frame,kind}) => <group rotation={[.04,Math.sin(frame/45)*.16,Math.sin(frame/50)*.05]}>
 <Box p={[0,1.45,0]} s={[1.55,2.85,.18]} color="#D8E3EB"/>
 <Box p={[0,1.45,.105]} s={[1.38,2.64,.035]} color="#132B42"/>
 <Box p={[0,2.42,.14]} s={[1.1,.38,.035]} color={kind==="hairstyle"?"#E97CA5":"#35CFC0"}/>
 {[0,1,2].map(i=><Box key={i} p={[0,1.72-i*.62,.15]} s={[1.05,.42,.04]} color={["#F2B65D","#62CFC4","#8D83EA"][i]}/>)}
 <Cylinder p={[0,.05,.16]} r={.09} h={.025} color="#EAF2F7"/>
 <Sphere p={[1.45,2.3,0]} r={.35} color="#F4C59B"/><Sphere p={[1.45,2.75,0]} r={.38} color="#202E43"/>
</group>;
const MapScene: React.FC<{frame:number}> = ({frame}) => <group rotation={[-.1,0,0]}>
 <Box p={[0,-.1,0]} s={[7,.18,5]} color="#E7E5D7"/>
 {Array.from({length:10},(_,i)=>{const x=(i%5-2)*1.25;const z=(Math.floor(i/5)-.5)*2;const h=.55+(i%3)*.25;return <group key={i} position={[x,0,z]}><Box p={[0,h/2,0]} s={[.8,h,.75]} color={["#1B7587","#E5A044","#3A997B"][i%3]}/><Cylinder p={[0,h+.4+Math.sin(frame/15+i)*.05,0]} r={.12} h={.55} color="#F05D79"/></group>})}
</group>;
const RadarScene: React.FC<{frame:number}> = ({frame}) => <group rotation={[0,frame*.006,0]}>
 <Cylinder p={[0,-.05,0]} r={2.45} h={.12} color="#1C4B5E"/>
 {[1.9,1.35,.8].map((r,i)=><mesh key={i} rotation={[-Math.PI/2,0,0]} position={[0,.03+i*.01,0]}><torusGeometry args={[r,.025,8,80]}/><meshStandardMaterial color={["#5CE1D6","#FFC66D","#F18CA6"][i]} emissive={["#1A6E79","#7C4B15","#6C2941"][i]} emissiveIntensity={.55}/></mesh>)}
 {Array.from({length:8},(_,i)=>{const a=i*Math.PI/4+frame*.012;return <Sphere key={i} p={[Math.cos(a)*1.6,.28,Math.sin(a)*1.6]} r={.12} color={i%2?"#F18CA6":"#FFC66D"}/>})}
</group>;
const Scene: React.FC<Props> = ({kind,frame,shot}) => <group rotation={[0,(shot-1)*.32+Math.sin(frame/95)*.07,0]} position={[0,-.4,0]}>
 {["hook","cta","risks","research"].includes(kind)?<Shop frame={frame}/>:null}
 {kind==="market"?<Storefronts/>:null}
 {kind==="location"?<MapScene frame={frame}/>:null}
 {["budget","expenses","revenue","scenarios","breakeven"].includes(kind)?<FinanceScene kind={kind} frame={frame}/>:null}
 {["hairstyle","booking","marketing"].includes(kind)?<PhoneScene frame={frame} kind={kind}/>:null}
 {["analytics","surprise"].includes(kind)?<RadarScene frame={frame}/>:null}
</group>;
export const Salon3D: React.FC<Props> = ({kind,frame,shot}) => {
 const {width,height}=useVideoConfig();
 return <ThreeCanvas width={width} height={height} camera={{position:[7,5.3,9],fov:38}} style={{width:"100%",height:"100%"}} gl={{alpha:true,antialias:true}}>
  <color attach="background" args={["#071321"]}/>
  <ambientLight intensity={1.0}/><directionalLight position={[6,9,7]} intensity={2.0} castShadow/>
  <pointLight position={[-5,3,4]} intensity={70} color="#35D5C5"/><pointLight position={[4,2,-4]} intensity={65} color="#F18CA6"/>
  <Scene kind={kind} frame={frame} shot={shot}/>
 </ThreeCanvas>;
};
