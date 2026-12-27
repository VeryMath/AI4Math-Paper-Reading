# Uniform limits in one sitting

## 1. Dependence of the threshold

Take real functions on a single set D. For each ε>0, pointwise convergence
allows a threshold N(x,ε) for each x in D, with |fₙ(x)−f(x)|<ε for every n≥N.
Uniform convergence requires one N(ε) that works simultaneously for every x.
To disprove the latter, fix an ε>0 and find, for arbitrarily large n, a point
xₙ in D with error at least ε. A point chosen once for all n is unnecessary.

For fₙ(x)=xⁿ and any fixed 0≤x<1, powers decrease to a limit L satisfying
L=xL, so L=0. At 1 every power is 1. On [0,1) the limit is continuous.
Yet the supremum error is 1 for each n, approached as x tends to 1 from below.
Even on [0,1] the error has supremum 1 and does not attain it, because the
error at 1 is zero. On [0,a] with 0<a<1 the maximum equals aⁿ and tends to zero.

## 2. Continuity at one point

Let D be a subset of the real line. Assume every fₙ is continuous at x₀ in D
and fₙ converges uniformly to f on D. Given ε>0, choose one index m with
|fₘ(x)−f(x)|<ε/3 everywhere in D. By continuity of this fixed fₘ there exists
δ>0 such that |fₘ(x)−fₘ(x₀)|<ε/3 whenever x∈D and |x−x₀|<δ. Then

    |f(x)−f(x₀)| ≤ |f(x)−fₘ(x)| + |fₘ(x)−fₘ(x₀)| + |fₘ(x₀)−f(x₀)| < ε.

With pointwise convergence alone the first term can demand a new m after
x has been chosen. The δ for the earlier m need no longer apply.

## 3. A moving witness

For 0<ε<1 choose xₙ=1−(1−ε)/(2n). It belongs to [0,1). Since
(1−u)ⁿ≥1−nu for 0≤u≤1 by induction, the error at xₙ is at least (1+ε)/2>ε.
This argument works at every positive integer n. A finite grid ending below 1
has a largest point a<1 and will eventually miss these witnesses.
