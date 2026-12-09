//! Dependency-free geometry primitives for EKTA CESA.
//! Matrices are row-major in memory and multiply column vectors: p' = M p.

#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Vec2 { pub x: f64, pub y: f64 }
#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Vec3 { pub x: f64, pub y: f64, pub z: f64 }

fn finite(v: &[f64]) -> bool { v.iter().all(|x| x.is_finite()) }

impl Vec2 {
    pub fn new(x:f64,y:f64)->Result<Self,&'static str>{
        if !finite(&[x,y]) { return Err("components must be finite"); }
        Ok(Self{x,y})
    }
    pub fn dot(self,r:Self)->f64 { self.x*r.x+self.y*r.y }
    pub fn norm(self)->f64 { self.dot(self).sqrt() }
    pub fn distance(self,r:Self)->f64 { (self-r).norm() }
    pub fn normalized(self)->Result<Self,&'static str>{
        let n=self.norm(); if n==0. { return Err("zero vector has no direction"); }
        Ok(self*(1./n))
    }
}
impl std::ops::Add for Vec2 { type Output=Self; fn add(self,r:Self)->Self{Self{x:self.x+r.x,y:self.y+r.y}} }
impl std::ops::Sub for Vec2 { type Output=Self; fn sub(self,r:Self)->Self{Self{x:self.x-r.x,y:self.y-r.y}} }
impl std::ops::Mul<f64> for Vec2 { type Output=Self; fn mul(self,s:f64)->Self{Self{x:self.x*s,y:self.y*s}} }

impl Vec3 {
    pub fn new(x:f64,y:f64,z:f64)->Result<Self,&'static str>{
        if !finite(&[x,y,z]) { return Err("components must be finite"); }
        Ok(Self{x,y,z})
    }
    pub fn dot(self,r:Self)->f64 { self.x*r.x+self.y*r.y+self.z*r.z }
    pub fn cross(self,r:Self)->Self{
        Self{x:self.y*r.z-self.z*r.y,y:self.z*r.x-self.x*r.z,z:self.x*r.y-self.y*r.x}
    }
    pub fn norm(self)->f64 { self.dot(self).sqrt() }
    pub fn distance(self,r:Self)->f64 { (self-r).norm() }
    pub fn normalized(self)->Result<Self,&'static str>{
        let n=self.norm(); if n==0. { return Err("zero vector has no direction"); }
        Ok(self*(1./n))
    }
}
impl std::ops::Add for Vec3 { type Output=Self; fn add(self,r:Self)->Self{Self{x:self.x+r.x,y:self.y+r.y,z:self.z+r.z}} }
impl std::ops::Sub for Vec3 { type Output=Self; fn sub(self,r:Self)->Self{Self{x:self.x-r.x,y:self.y-r.y,z:self.z-r.z}} }
impl std::ops::Mul<f64> for Vec3 { type Output=Self; fn mul(self,s:f64)->Self{Self{x:self.x*s,y:self.y*s,z:self.z*s}} }

#[derive(Debug, Clone, Copy, PartialEq)]
pub struct Mat4 { pub rows:[[f64;4];4] }
impl Mat4 {
    pub fn identity()->Self{Self{rows:[[1.,0.,0.,0.],[0.,1.,0.,0.],[0.,0.,1.,0.],[0.,0.,0.,1.]]}}
    pub fn translation(x:f64,y:f64,z:f64)->Result<Self,&'static str>{
        if !finite(&[x,y,z]) { return Err("translation must be finite"); }
        Ok(Self{rows:[[1.,0.,0.,x],[0.,1.,0.,y],[0.,0.,1.,z],[0.,0.,0.,1.]]})
    }
    pub fn scale(x:f64,y:f64,z:f64)->Result<Self,&'static str>{
        if !finite(&[x,y,z]) { return Err("scale must be finite"); }
        Ok(Self{rows:[[x,0.,0.,0.],[0.,y,0.,0.],[0.,0.,z,0.],[0.,0.,0.,1.]]})
    }
    pub fn multiply(self,r:Self)->Self{
        let mut out=[[0.;4];4];
        for (i,row) in out.iter_mut().enumerate(){for (j,v) in row.iter_mut().enumerate(){
            *v=(0..4).map(|k|self.rows[i][k]*r.rows[k][j]).sum();
        }}
        Self{rows:out}
    }
    pub fn transform_point(self,p:Vec3)->Result<Vec3,&'static str>{
        let v=[p.x,p.y,p.z,1.]; let mut o=[0.;4];
        for (i,x) in o.iter_mut().enumerate(){*x=(0..4).map(|j|self.rows[i][j]*v[j]).sum();}
        if o[3]==0. || !finite(&o) { return Err("invalid homogeneous result"); }
        Vec3::new(o[0]/o[3],o[1]/o[3],o[2]/o[3])
    }
}
pub fn bezier_point(points:&[Vec3],t:f64)->Result<Vec3,&'static str>{
    if points.is_empty(){return Err("control points cannot be empty");}
    if !t.is_finite() || t < 0.0 || t > 1.0{return Err("t must be in [0,1]");}
    let mut work=points.to_vec();
    while work.len()>1{work=work.windows(2).map(|w|w[0]*(1.-t)+w[1]*t).collect();}
    Ok(work[0])
}
pub fn bezier_point_2d(points:&[Vec2],t:f64)->Result<Vec2,&'static str>{
    if points.is_empty(){return Err("control points cannot be empty");}
    if !t.is_finite() || t < 0.0 || t > 1.0{return Err("t must be in [0,1]");}
    let mut work=points.to_vec();
    while work.len()>1{work=work.windows(2).map(|w|w[0]*(1.0-t)+w[1]*t).collect();}
    Ok(work[0])
}
pub fn ray_plane_intersection(o:Vec3,d:Vec3,p:Vec3,n:Vec3,epsilon:f64)->Result<Option<Vec3>,&'static str>{
    if !epsilon.is_finite() || epsilon<0. {return Err("epsilon must be finite and non-negative");}
    let denom=n.dot(d); let numer=n.dot(p-o);
    if denom.abs()<=epsilon{return Ok(None);}
    let t=numer/denom; if t<0.{return Ok(None);}
    Ok(Some(o+d*t))
}

#[cfg(test)]
mod tests{
    use super::*;
    #[test] fn vector_cross_and_norm(){
        let x=Vec3::new(1.,0.,0.).unwrap(); let y=Vec3::new(0.,1.,0.).unwrap();
        assert_eq!(x.cross(y),Vec3::new(0.,0.,1.).unwrap()); assert_eq!(Vec3::new(3.,4.,0.).unwrap().norm(),5.);
    }
    #[test] fn translation(){
        let p=Vec3::new(1.,2.,3.).unwrap(); let m=Mat4::translation(4.,-2.,1.).unwrap();
        assert_eq!(m.transform_point(p).unwrap(),Vec3::new(5.,0.,4.).unwrap());
    }
    #[test] fn bezier_midpoint(){
        let p=[Vec3::new(0.,0.,0.).unwrap(),Vec3::new(2.,2.,0.).unwrap()];
        assert_eq!(bezier_point(&p,0.5).unwrap(),Vec3::new(1.,1.,0.).unwrap());
    }
    #[test] fn bezier_2d_midpoint(){
        let p=[Vec2::new(0.,0.).unwrap(),Vec2::new(2.,2.).unwrap()];
        assert_eq!(bezier_point_2d(&p,0.5).unwrap(),Vec2::new(1.,1.).unwrap());
    }
    #[test] fn ray_plane_hit(){
        let o=Vec3::new(0.,0.,0.).unwrap(); let d=Vec3::new(0.,0.,1.).unwrap();
        let p=Vec3::new(0.,0.,5.).unwrap(); let n=Vec3::new(0.,0.,1.).unwrap();
        assert_eq!(ray_plane_intersection(o,d,p,n,1e-12).unwrap(),Some(p));
    }
}
