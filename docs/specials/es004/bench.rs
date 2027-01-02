use std::{hint::black_box, time::Instant};
fn dot(x: &[f64], y: &[f64]) -> f64 {
    assert_eq!(x.len(), y.len());
    let mut s = 0.0;
    for (&a, &b) in x.iter().zip(y.iter()) { s += a * b; }
    s
}
fn main() {
    let n: usize = 1_000_000;
    let x: Vec<f64> = (0..n).map(|i| ((i*17%1024) as f64-512.0)/1024.0).collect();
    let y: Vec<f64> = (0..n).map(|i| ((i*31%1024) as f64-512.0)/1024.0).collect();
    for _ in 0..3 { black_box(dot(black_box(&x),black_box(&y))); }
    for _ in 0..15 {
        let start = Instant::now();
        let s = black_box(dot(black_box(&x),black_box(&y)));
        println!("{:.9} {:.15}",start.elapsed().as_secs_f64(),s);
    }
}
