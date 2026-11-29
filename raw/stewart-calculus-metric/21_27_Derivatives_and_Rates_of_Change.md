# 2.7 Derivatives and Rates of Change

# CHAPTER 2    Limits and Derivatives

71. Use a graph to find a number N such that if x . N then Z 3x 2 1 1 2x 2 1 x 1 1 2 1.5 Z , 0.05 72. For the limit xl` 1 2 3x sx 2 1 1 −23 illustrate Definition 7 by finding values of N that correspond to « −0.1 and « −0.05. 73. For the limit x l2` 1 2 3x sx 2 1 1 −3 illustrate Definition 8 by finding values of N that correspond to « −0.1 and « −0.05. 74. For the limit x l ` sx ln x −` illustrate Definition 9 by finding a value of N that corresponds to M −100. 75. (a) How large do we have to take x so that 1yx 2 , 0.0001?

(b) Taking r −2 in Theorem 5, we have the statement x l ` 1 x 2 −0

Prove this directly using Definition 7. ; ; ; ; 76. (a) How large do we have to take x so that 1ysx , 0.0001?

(b) Taking r −1 2 in Theorem 5, we have the statement x l ` 1 sx −0

Prove this directly using Definition 7. 77. Use Definition 8 to prove that lim x l2` 1 x −0. 78. Prove, using Definition 9, that lim x l ` x 3 −`. 79. Use Definition 9 to prove that lim x l ` e x −`. 80. Formulate a precise definition of x l2` f sxd −2`

Then use your definition to prove that x l2` s1 1 x 3d −2` 81. (a) Prove that xl` f sxd −lim t l 01 f s1ytd

and xl2` f sxd −lim t l 02 f s1ytd

assuming that these limits exist.

(b) Use part (a) and Exercise 65 to find x l 01 x sin 1 Derivatives and Rates of Change Now that we have defined limits and have learned techniques for computing them, we revisit the problems of finding tangent lines and velocities from Section 2.1. The special type of limit that occurs in both of these problems is called a derivative and we will see that it can be interpreted as a rate of change in any of the natural or social sciences or engineering. ■ Tangents If a curve C has equation y −fsxd and we want to find the tangent line to C at the point Psa, fsadd, then we consider (as we did in Section 2.1) a nearby point Qsx, fsxdd, where x ± a, and compute the slope of the secant line PQ: mPQ − fsxd 2 fsad x 2 a 2.7

SECTION 2.7 Derivatives and Rates of Change Then we let Q approach P along the curve C by letting x approach a. If mPQ approaches a number m, then we define the tangent line , to be the line through P with slope m. (This amounts to saying that the tangent line is the limiting position of the secant line PQ as Q approaches P. See Figure 1.)

m −lim x l a fsxd 2 fsad x 2 a provided that this limit exists. In our first example we confirm the guess we made in Example 2.1.1. EXAMPLE 1 Find an equation of the tangent line to the parabola y −x 2 at the point Ps1, 1d. SOLUTION Here we have a −1 and fsxd −x 2, so the slope is m −lim x l1 fsxd 2 fs1d x 2 1 −lim x l1 x 2 2 1 x 2 1 −lim x l1 sx 2 1dsx 1 1d x 2 1 −lim x l1 sx 1 1d −1 1 1 −2 Using the point-slope form of the equation of a line, we find that an equation of the tangent line at s1, 1d is

y 2 1 −2sx 2 1d or y −2x 2 1 n We sometimes refer to the slope of the tangent line to a curve at a point as the slope of the curve at the point. The idea is that if we zoom in far enough toward the point, the curve looks almost like a straight line. Figure 2 illustrates this procedure for the curve y −x 2 in Example 1. The more we zoom in, the more the parabola looks like a line. In other words, the curve becomes almost indistinguishable from its tangent line. (1, 1) (1, 1) 1.5 0.5 1.5 (1, 1) 1.1 0.9 1.1 FIGURE 2 Zooming in toward the point (1, 1) on the parabola y −x 2 y P Q Q Q y a P{a, f(a)} ƒ-f(a) x-a Q{x, ƒ} FIGURE 1 Point-slope form for a line through the point sx1, y1d with slope m: y 2 y1 −msx 2 x1d Definition The tangent line to the curve y −fsxd at the point Psa, fsadd is the line through P with slope

# CHAPTER 2    Limits and Derivatives

There is another expression for the slope of a tangent line that is sometimes easier to use. If h −x 2 a, then x −a 1 h and so the slope of the secant line PQ is mPQ − fsa 1 hd 2 fsad h (See Figure 3 where the case h . 0 is illustrated and Q is located to the right of P. If it happened that h , 0, however, Q would be to the left of P.) Notice that as x approaches a, h approaches 0 (because h −x 2 a) and so the expression for the slope of the tangent line in Definition 1 becomes m −lim h l 0 fsa 1 hd 2 fsad h EXAMPLE 2 Find an equation of the tangent line to the hyperbola y −3yx at the point s3, 1d. SOLUTION Let fsxd −3yx. Then, by Equation 2, the slope of the tangent at s3, 1d is m −lim h l 0 fs3 1 hd 2 fs3d h −lim h l 0 3 1 h 2 1 h −lim h l 0 3 2 s3 1 hd 3 1 h h −lim h l 0 2h hs3 1 hd −lim h l 0 2 3 1 h −2 1 Therefore an equation of the tangent at the point s3, 1d is y 2 1 −21 3sx 2 3d which simplifies to x 1 3y 2 6 −0 The hyperbola and its tangent are shown in Figure 4. n ■ Velocities In Section 2.1 we investigated the motion of a ball dropped from the CN Tower and defined its velocity to be the limiting value of average velocities over shorter and shorter time periods. In general, suppose an object moves along a straight line according to an equation of motion s −fstd, where s is the displacement (directed distance) of the object from the origin at time t. The function f that describes the motion is called the position function of the object. In the time interval from t −a to t −a 1 h , the change in position is fsa 1 hd 2 fsad. (See Figure 5.) y a a+h P{a, f(a)} h Q{a+h, f(a+h)} f(a+h)-f(a) FIGURE 3 y= (3, 1) x+3y-6=0 y FIGURE 4 s f(a+h)-f(a) position at time t=a position at time t=a+h f(a) f(a+h) FIGURE 5

SECTION 2.7 Derivatives and Rates of Change The average velocity over this time interval is average velocity −displacement time − fsa 1 hd 2 fsad h which is the same as the slope of the secant line PQ in Figure 6. Now suppose we compute the average velocities over shorter and shorter time intervals fa, a 1 hg. In other words, we let h approach 0. As in the example of the falling ball, we define the velocity (or instantaneous velocity) vsad at time t −a to be the limit of these average velocities.

vsad −lim h l 0 fsa 1 hd 2 fsad h provided that this limit exists. This means that the velocity at time t −a is equal to the slope of the tangent line at P (compare Equation 2 and the expression in Definition 3). Now that we know how to compute limits, let’s reconsider the problem of the falling ball from Example 2.1.3. EXAMPLE 3 Suppose that a ball is dropped from the upper observation deck of the CN Tower, 450 m above the ground. (a) What is the velocity of the ball after 5 seconds? (b) How fast is the ball traveling when it hits the ground? SOLUTION Since two different velocities are requested, it’s efficient to start by finding the velocity at a general time t −a. Using the equation of motion s −fstd −4.9t 2, we have vsad −lim h l 0 fsa 1 hd 2 fsad h −lim h l 0 4.9sa 1 hd2 2 4.9a 2 h −lim h l 0 4.9sa 2 1 2ah 1 h 2 2 a 2d h −lim h l 0 4.9s2ah 1 h 2d h −lim hl0 4.9hs2a 1 hd h −lim h l 0 4.9s2a 1 hd −9.8a (a) The velocity after 5 seconds is vs5d −s9.8ds5d −49 mys. (b) Since the observation deck is 450 m above the ground, the ball will hit the ground at the time t when sstd −450, that is, 4.9t 2 −450 This gives t 2 −450 4.9 and t −Î 4.9 < 9.6 s Recall from Section 2.1: The dis­tance (in meters) fallen after t seconds is 4.9t 2. P{a, f(a)} Q{a+h, f(a+h)} h a+h a s t mPQ= average velocity f(a+h)-f(a) h FIGURE 6 Definition The instantaneous velocity of an object with position function fstd at time t −a is

# CHAPTER 2    Limits and Derivatives

The velocity of the ball as it hits the ground is therefore

vSÎ 4.9D −9.8Î450 4.9 < 94 mys n ■ Derivatives We have seen that the same type of limit arises in finding the slope of a tangent line (Equation 2) or the velocity of an object (Definition 3). In fact, limits of the form h l 0 fsa 1 hd 2 fsad h arise whenever we calculate a rate of change in any of the sciences or engineering, such as a rate of reaction in chemistry or a marginal cost in economics. Since this type of limit occurs so widely, it is given a special name and notation. The derivative of a function f at a number a, denoted by f9sad, is f9sad −lim h l 0 fsa 1 hd 2 fsad h if this limit exists. f9sad is read “f prime of a.” If we write x −a 1 h, then we have h −x 2 a and h approaches 0 if and only if x approaches a. Therefore an equivalent way of stating the definition of the derivative, as we saw in finding tangent lines (see Definition 1), is f9sad −lim x l a fsxd 2 fsad x 2 a EXAMPLE 4 Use Definition 4 to find the derivative of the function fsxd −x 2 2 8x 1 9 at the numbers (a) 2 and (b) a. SOLUTION (a) From Definition 4 we have f9s2d −lim h l 0 fs2 1 hd 2 fs2d h −lim h l 0 s2 1 hd2 2 8s2 1 hd 1 9 2 s23d h −lim h l 0 4 1 4h 1 h 2 2 16 2 8h 1 9 1 3 h −lim h l 0 h 2 2 4h h −lim h l 0 hsh 2 4d h −lim h l 0 sh 2 4d −24 Definitions 4 and 5 are equivalent, so we can use either one to compute the derivative. In practice, Definition 4 often leads to simpler computations. Definition

SECTION 2.7 Derivatives and Rates of Change (b) f9sad −lim h l 0 fsa 1 hd 2 fsad h

−lim h l 0 fsa 1 hd2 2 8sa 1 hd 1 9g 2 fa 2 2 8a 1 9g h

−lim h l 0 a 2 1 2ah 1 h 2 2 8a 2 8h 1 9 2 a 2 1 8a 2 9 h

−lim h l 0 2ah 1 h 2 2 8h h −lim h l 0 s2a 1 h 2 8d −2a 2 8 As a check on our work in part (a), notice that if we let a −2, then f9s2d −2s2d 2 8 −24. n EXAMPLE 5 Use Equation 5 to find the derivative of the function fsxd −1ysx at the number a sa . 0d. SOLUTION From Equation 5 we get f9sad −lim x l a fsxd 2 fsad x 2 a −lim x l a sx sa x 2 a −lim x l a sx sa x 2 a ? sx sa sx sa −lim x l a sa 2 sx sax sx 2 ad −lim x l a sa 2 sx sax sx 2 ad ? sa 1 sx sa 1 sx −lim x l a 2sx 2 ad sax sx 2 ad(sa 1 sx ) −lim x l a sax (sa 1 sx ) − sa 2 (sa 1 sa ) − a ? 2 sa −2 2a3y2 You can verify that using Definition 4 gives the same result. n We defined the tangent line to the curve y −fsxd at the point Psa, fsadd to be the line that passes through P and has slope m given by Equation 1 or 2. Since, by Defini­tion 4 (and Equation 5), this is the same as the derivative f9sad, we can now say the following. The tangent line to y −fsxd at sa, fsadd is the line through sa, fsadd whose slope is equal to f9sad, the derivative of f at a. If we use the point-slope form of the equation of a line, we can write an equation of the tangent line to the curve y −fsxd at the point sa, fsadd: y 2 fsad −f9sadsx 2 ad

# CHAPTER 2    Limits and Derivatives

EXAMPLE 6 Find an equation of the tangent line to the parabola y −x 2 2 8x 1 9 at the point s3, 26d. SOLUTION From Example 4(b) we know that the derivative of fsxd −x 2 2 8x 1 9 at the number a is f9sad −2a 2 8. Therefore the slope of the tangent line at s3, 26d is f9s3d −2s3d 2 8 −22. Thus an equation of the tangent line, shown in Figure 7, is

y 2 s26d −s22dsx 2 3d or y −22x n ■ Rates of Change Suppose y is a quantity that depends on another quantity x. Thus y is a function of x and we write y −fsxd. If x changes from x1 to x2 , then the change in x (also called the increment of x) is Dx −x2 2 x1 and the corresponding change in y is Dy −fsx2d 2 fsx1d The difference quotient Dy Dx − fsx2d 2 fsx1d x2 2 x1 is called the average rate of change of y with respect to x over the interval fx1, x2g and can be interpreted as the slope of the secant line PQ in Figure 8. average rate of change mPQ instantaneous rate of change slope of tangent at P y ⁄ Q{¤, ‡} Îx Îy P{⁄, ﬂ} ¤ By analogy with velocity, we consider the average rate of change over smaller and smaller intervals by letting x2 approach x1 and therefore letting Dx approach 0. The limit of these average rates of change is called the (instantaneous) rate of change of y with respect to x at x −x1, which (as in the case of velocity) is interpreted as the slope of the tangent to the curve y −fsxd at Psx1, fsx1dd: instantaneous rate of change −lim

Dx l 0 Dy Dx −lim x2l x1 fsx2d 2 fsx1d x2 2 x1 We recognize this limit as being the derivative f9sx1d. We know that one interpretation of the derivative f9sad is as the slope of the tangent line to the curve y −fsxd when x −a. We now have a second interpretation: The derivative f9sad is the instantaneous rate of change of y −fsxd with respect to x when x −a. y=≈-8x+9 (3, _6) y=_2x y FIGURE 7 FIGURE 8

SECTION 2.7 Derivatives and Rates of Change The connection with the first interpretation is that if we sketch the curve y −fsxd, then the instantaneous rate of change is the slope of the tangent to this curve at the point where x −a. This means that when the derivative is large (and therefore the curve is steep, as at the point P in Figure 9), the y-values change rapidly. When the derivative is small, the curve is relatively flat (as at point Q) and the y-values change slowly. In particular, if s −fstd is the position function of a particle that moves along a straight line, then f9sad is the rate of change of the displacement s with respect to the time t. In other words, f9sad is the velocity of the particle at time t −a. The speed of the particle is the absolute value of the velocity, that is, | f9sad|. In the next example we discuss the meaning of the derivative of a function that is defined verbally. EXAMPLE 7 A manufacturer produces bolts of a fabric with a fixed width. The cost of producing x meters of this fabric is C −fsxd dollars. (a) What is the meaning of the derivative f9sxd? What are its units? (b) In practical terms, what does it mean to say that f9s1000d −9? (c) Which do you think is greater, f9s50d or f9s500d? What about f9s5000d? SOLUTION (a) The derivative f9sxd is the instantaneous rate of change of C with respect to x; that is, f9sxd means the rate of change of the production cost with respect to the number of meters produced. (Economists call this rate of change the marginal cost. This idea is discussed in more detail in Sections 3.7 and 4.7.) Because f9sxd −lim Dx l 0 DC the units for f9sxd are the same as the units for the difference quotient DCyDx. Since DC is measured in dollars and Dx in meters, it follows that the units for f9sxd are dollars per meter. (b) The statement that f9s1000d −9 means that, after 1000 meters of fabric have been manufactured, the rate at which the production cost is increasing is $9ymeter. (When x −1000, C is increasing 9 times as fast as x.) Since Dx −1 is small compared with x −1000, we could use the approximation f9s1000d < DC Dx −DC −DC and say that the cost of manufacturing the 1000th meter (or the 1001st) is about $9. (c) The rate at which the production cost is increasing (per meter) is probably lower when x −500 than when x −50 (the cost of making the 500th meter is less than the cost of the 50th meter) because of economies of scale. (The manufacturer makes more efficient use of the fixed costs of production.) So f9s50d . f9s500d But, as production expands, the resulting large-scale operation might become inefficient and there might be overtime costs. Thus it is possible that the rate of increase of costs will eventually start to rise. So it may happen that

f9s5000d . f9s500d n In the following example we estimate the rate of change of the national debt with respect to time. Here the function is defined not by a formula but by a table of values. FIGURE 9 The y-values are changing rapidly at P and slowly at Q. P Q y Here we are assuming that the cost function is well behaved; in other words, Csxd doesn’t oscillate rapidly near x −1000.

# CHAPTER 2    Limits and Derivatives

EXAMPLE 8 Let Dstd be the US national debt at time t. The table in the margin gives approximate values of this function by providing end of year estimates, in billions of dollars, from 2000 to 2016. Interpret and estimate the value of D9s2008d. SOLUTION The derivative D9s2008d means the rate of change of D with respect to t when t −2008, that is, the rate of increase of the national debt in 2008. According to Equation 5, D9s2008d − t l 2008 Dstd 2 Ds2008d t 2 2008 One way we can estimate this value is to compare average rates of change over different time intervals by computing difference quotients, as compiled in the following table. t Time interval Average rate of change − Dstd 2 Ds2008d t 2 2008 [2000, 2008] 629.7 [2004, 2008] 775.93 [2008, 2012] 1433.23 [2008, 2016] 1159.63 From this table we see that D9s2008d lies somewhere between 775.93 and 1433.23 billion dollars per year. [Here we are making the reasonable assumption that the debt didn’t fluctuate wildly between 2004 and 2012.] A good estimate for the rate of increase of the US national debt in 2008 would be the average of these two numbers, namely D9s2008d < 1105 billion dollars per year Another method would be to plot the debt function and estimate the slope of the tangent line when t −2008. n In Examples 3, 7, and 8 we saw three specific examples of rates of change: the velocity of an object is the rate of change of displacement with respect to time; marginal cost is the rate of change of production cost with respect to the number of items produced; the rate of change of the debt with respect to time is of interest in economics. Here is a small sample of other rates of change: In physics, the rate of change of work with respect to time is called power. Chemists who study a chemical reaction are interested in the rate of change in the concentration of a reactant with respect to time (called the rate of reaction). A biologist is interested in the rate of change of the population of a colony of bacteria with respect to time. In fact, the computation of rates of change is important in all of the natural sciences, in engineering, and even in the social sciences. Further examples will be given in Section 3.7. All these rates of change are derivatives and can therefore be interpreted as slopes of tangents. This gives added significance to the solution of the tangent problem. Whenever we solve a problem involving tangent lines, we are not just solving a problem in geometry. We are also implicitly solving a great variety of problems involving rates of change in science and engineering. t Dstd 5662.2 7596.1 10,699.8 16,432.7 19,976.8 Source: US Dept. of the Treasury A Note On Units The units for the average rate of change DDyDt are the units for DD divided by the units for Dt, namely billions of dollars per year. The instantaneous rate of change is the limit of the average rates of change, so it is measured in the same units: billions of dollars per year.

SECTION 2.7 Derivatives and Rates of Change 2.7 Exercises 1. A curve has equation y −f sxd.

(a) Write an expression for the slope of the secant line through the points Ps3, f s3dd and Qsx, f sxdd.

(b) Write an expression for the slope of the tangent line at P. 2. Graph the curve y −e x in the viewing rectangles f21, 1g by f0, 2g, f20.5, 0.5g by f0.5, 1.5g, and f20.1, 0.1g by f0.9, 1.1g. What do you notice about the curve as you zoom in toward the point s0, 1d? 3. (a) Find the slope of the tangent line to the parabola y −x 2 1 3x at the point s21, 22d (i) using Definition 1 (ii) using Equation 2

(b) Find an equation of the tangent line in part (a).

(c) Graph the parabola and the tangent line. As a check on your work, zoom in toward the point s21, 22d until the parabola and the tangent line are indistinguishable. 4. (a) Find the slope of the tangent line to the curve y −x 3 1 1 at the point s1, 2d (i) using Definition 1 (ii) using Equation 2

(b) Find an equation of the tangent line in part (a).

(c) Graph the curve and the tangent line in successively smaller viewing rectangles centered at s1, 2d until the curve and the line appear to coincide. 5–8 Find an equation of the tangent line to the curve at the given point. 5. y −2x 2 2 5x 1 1, s3, 4d 6. y −x 2 2 2x 3, s1, 21d 7. y −x 1 2 x 2 3, s2, 24d 8. y −s1 2 3x , s21, 2d 9. (a) Find the slope of the tangent to the curve y −3 1 4x 2 2 2x 3 at the point where x −a.

(b) Find equations of the tangent lines at the points s1, 5d and s2, 3d.

(c) Graph the curve and both tangents on a common screen. 10. (a) Find the slope of the tangent to the curve y −2sx at the point where x −a.

(b) Find equations of the tangent lines at the points s1, 2d and s9, 6d.

(c) Graph the curve and both tangents on a common screen. 11. A cliff diver plunges from a height of 30 m above the water surface. The distance the diver falls in t seconds is given by the function dstd −4.9t 2 m.

(a) After how many seconds will the diver hit the water?

(b) With what velocity does the diver hit the water? ; ; ; ; ; 12. If a rock is thrown upward on the planet Mars with a velocity of 10 mys, its height (in meters) after t seconds is given by H −10t 2 1.86t 2.

(a) Find the velocity of the rock after one second.

(b) Find the velocity of the rock when t −a.

(c) When will the rock hit the surface?

(d) With what velocity will the rock hit the surface? 13. The displacement (in meters) of a particle moving in a straight line is given by the equation of motion s −1yt 2, where t is measured in seconds. Find the velocity of the par­ticle at times t −a, t −1, t −2, and t −3. 14. The displacement (in meters) of a particle moving in a straight line is given by s −1 2t 2 2 6t 1 23, where t is measured in seconds.

(a) Find the average velocity over each time interval: (i) f4, 8g (ii) f6, 8g (iii) f8, 10g (iv) f8, 12g

(b) Find the instantaneous velocity when t −8.

(c) Draw the graph of s as a function of t and draw the secant lines whose slopes are the average velocities in part (a). Then draw the tangent line whose slope is the instantaneous velocity in part (b). 15. (a) A particle starts by moving to the right along a horizontal line; the graph of its position function is shown in the figure. When is the particle moving to the right? Moving to the left? Standing still?

(b) Draw a graph of the velocity function. s (meters) t (seconds) 16. Shown are graphs of the position functions of two runners, A and B, who run a 100-meter race and finish in a tie.

(a) Describe and compare how the runners run the race.

(b) At what time is the distance between the runners the greatest?

(c) At what time do they have the same velocity? s (meters) t (seconds) A B

# CHAPTER 2    Limits and Derivatives

17. For the function t whose graph is given, arrange the following numbers in increasing order and explain your reasoning: t9s22d t9s0d t9s2d t9s4d y=© _1 y 18. The graph of a function f is shown.

(a) Find the average rate of change of f on the interval f20, 60g.

(b) Identify an interval on which the average rate of change of f is 0.

(c) Compute f s40d 2 f s10d 40 2 10

What does this value represent geometrically?

(d) Estimate the value of f 9s50d.

(e) Is f 9s10d . f 9s30d?

(f ) Is f 9s60d . f s80d 2 f s40d 80 2 40 ? Explain. y 19–20 Use Definition 4 to find f 9sad at the given number a. 19. f sxd −s4x 1 1 , a −6 20. f sxd −5x 4, a −21 21–22 Use Equation 5 to find f 9sad at the given number a. 21. f sxd − x 2 x 1 6, a −3 22. f sxd − s2x 1 2 , a −1 23–26 Find f 9sad. 23. f sxd −2x 2 2 5x 1 3 24. f std −t 3 2 3t 25. f std − t 2 1 1 26. f sxd − 1 2 4x 27. Find an equation of the tangent line to the graph of y −Bsxd at x −6 if Bs6d −0 and B9s6d −2 1 2. 28. Find an equation of the tangent line to the graph of y −tsxd at x −5 if ts5d −23 and t9s5d −4. 29. If f sxd −3x 2 2 x 3, find f 9s1d and use it to find an equation of the tangent line to the curve y −3x 2 2 x 3 at the point s1, 2d. 30. If tsxd −x 4 2 2, find t9s1d and use it to find an equation of the tangent line to the curve y −x 4 2 2 at the point s1, 21d. 31. (a) If Fsxd −5xys1 1 x 2d, find F9s2d and use it to find an equation of the tangent line to the curve y −5xys1 1 x 2d at the point s2, 2d.

(b) Illustrate part (a) by graphing the curve and the tangent line on the same screen. 32. (a) If Gsxd −4x 2 2 x 3, find G9sad and use it to find equations of the tangent lines to the curve y −4x 2 2 x 3 at the points s2, 8d and s3, 9d.

(b) Illustrate part (a) by graphing the curve and the tangent lines on the same screen. 33. If an equation of the tangent line to the curve y −f sxd at the point where a −2 is y −4x 2 5, find f s2d and f 9s2d. 34. If the tangent line to y −f sxd at (4, 3) passes through the point (0, 2), find f s4d and f 9s4d. 35–36 A particle moves along a straight line with equation of motion s −f std, where s is measured in meters and t in seconds. Find the velocity and the speed when t −4. 35. f std −80t 2 6t 2 36. f std −10 1 t 1 1 37. A warm can of soda is placed in a cold refrigerator. Sketch the graph of the temperature of the soda as a function of time. Is the initial rate of change of temperature greater or less than the rate of change after an hour? 38. A roast turkey is taken from an oven when its temperature has reached 85°C and is placed on a table in a room where the temperature is 24°C. The graph shows how the temperature of the turkey decreases and eventually approaches room temperature. By measuring the slope of the tangent, estimate the rate of change of the temperature after an hour. P T (°F) t (min) 39. Sketch the graph of a function f for which f s0d −0, f 9s0d −3, f 9s1d −0, and f 9s2d −21. ; ;

SECTION 2.7 Derivatives and Rates of Change 53. The quantity of oxygen that can dissolve in water depends on the temperature of the water. (So thermal pollution influences the oxygen content of water.) The graph shows how oxygen solubility S varies as a function of the water temperature T.

(a) What is the meaning of the derivative S9sTd? What are its units?

(b) Estimate the value of S9s16d and interpret it. (mg/L) S T (°C) Source: C. Kupchella et al., Environmental Science: Living Within the System of Nature, 2d ed. (Boston: Allyn and Bacon, 1989). 54. The graph shows the influence of the temperature T on the maximum sustainable swimming speed S of Coho salmon.

(a) What is the meaning of the derivative S9sTd? What are its units?

(b) Estimate the values of S9s15d and S9s25d and interpret them. S (cm/s) T (°C) 55. Researchers measured the average blood alcohol concen­- tration Cstd of eight men starting one hour after consumption of 30 mL of ethanol (corresponding to two alcoholic drinks). t (hours) 1.0 1.5 2.0 2.5 3.0 Cstd sgydLd 0.033 0.024 0.018 0.012 0.007

(a) Find the average rate of change of C with respect to t over each time interval: (i) f1.0, 2.0g (ii) f1.5, 2.0g (iii) f2.0, 2.5g (iv) f2.0, 3.0g

In each case, include the units.

(b) Estimate the instantaneous rate of change at t −2 and interpret your result. What are the units? Source: Adapted from P. Wilkinson et al., “Pharmacokinetics of Ethanol after Oral Administration in the Fasting State,” Journal of Pharmacokinetics and Biopharmaceutics 5 (1977): 207–24. 40. Sketch the graph of a function t for which ts0d −ts2d −ts4d −0, t9s1d −t9s3d −0, t9s0d −t9s4d −1, t9s2d −21, limx l ` tsxd −`, and limx l 2` tsxd −2`. 41. Sketch the graph of a function t that is continuous on its domain s25, 5d and where ts0d −1, t9s0d −1, t9s22d −0, limx l 251 tsxd −`, and limx l52 tsxd −3. 42. Sketch the graph of a function f where the domain is s22, 2d, f 9s0d −22, lim x l 22 f sxd −`, f is continuous at all numbers in its domain except 61, and f is odd. 43–48 Each limit represents the derivative of some function f at some number a. State such an f and a in each case. 43. lim h l 0 s9 1 h 2 3 h

44. lim h l 0 e221h 2 e22 h 45. lim x l 2 x6 2 64 x 2 2 46. x l 1y4 x 2 4 x 2 1 47. lim hl0 tanS

4 1 hD 2 1 h

48.

l y6 sin 2 1

49. The cost (in dollars) of producing x units of a certain commodity is Csxd −5000 1 10x 1 0.05x 2.

(a) Find the average rate of change of C with respect to x when the production level is changed

(i) from x −100 to x −105

(ii) from x −100 to x −101

(b) Find the instantaneous rate of change of C with respect to x when x −100. (This is called the marginal cost. Its significance will be explained in Section 3.7.) 50. Let Hstd be the daily cost (in dollars) to heat an office building when the outside temperature is t degrees Celsius.

(a) What is the meaning of H9s14d? What are its units?

(b) Would you expect H9s14d to be positive or negative? Explain. 51. The cost of producing x kilograms of gold from a new gold mine is C −f sxd dollars.

(a) What is the meaning of the derivative f 9sxd? What are its units?

(b) What does the statement f 9s22d −17 mean?

(c) Do you think the values of f 9sxd will increase or decrease in the short term? What about the long term? Explain. 52. The quantity (in kilograms) of a gourmet ground coffee that is sold by a coffee company at a price of p dollars per kilogram is Q −f s pd.

(a) What is the meaning of the derivative f 9s8d? What are its units?

(b) Is f 9s8d positive or negative? Explain.

# CHAPTER 2    Limits and Derivatives

56. The number N of locations of a popular coffeehouse chain is given in the table. (The numbers of locations as of October 1 are given.) Year N 16,680 16,858 18,066 21,366 25,085

(a) Find the average rate of growth (i) from 2008 to 2010 (ii) from 2010 to 2012

In each case, include the units. What can you conclude?

(b) Estimate the instantaneous rate of growth in 2010 by taking the average of two average rates of change. What are its units?

(c) Estimate the instantaneous rate of growth in 2010 by measuring the slope of a tangent. 57–58 Determine whether f 9s0d exists. 57. f sxd −H x sin 1 x if x ± 0 if x −0 58. f sxd −H x 2 sin 1 x if x ± 0 if x −0 59. (a) Graph the function f sxd −sin x 2 1000 sins1000xd in the viewing rectangle f22, 2g by f24, 4g. What slope does the graph appear to have at the origin?

(b) Zoom in to the viewing window f20.4, 0.4g by f20.25, 0.25g and estimate the value of f 9s0d. Does this agree with your answer from part (a)?

(c) Now zoom in to the viewing window f20.008, 0.008g by f20.005, 0.005g. Do you wish to revise your estimate for f 9s0d? 60. Symmetric Difference Quotients In Example 8 we approximated an instantaneous rate of change by averaging two average rates of change. An alternative method is to use a single average rate of change over an interval centered at the desired value. We define the symmetric difference quotient of a function f at x −a on the interval fa 2 d, a 1 d g as f sa 1 dd 2 f sa 2 dd sa 1 dd 2 sa 2 dd −f sa 1 dd 2 f sa 2 dd 2d

(a) Compute the symmetric difference quotient for the function D in Example 8 on the interval f2004, 2012g and verify that your result agrees with the estimate for D9s2008d computed in the example.

(b) Show that the symmetric difference quotient of a function f at x −a is equivalent to averaging the average rates of change of f over the intervals fa 2 d, ag and fa, a 1 dg.

(c) Use a symmetric difference quotient to estimate f 9s1d for f sxd −x 3 2 2x 2 1 2 with d −0.4. Draw a graph of f along with secant lines corresponding to average rates of change over the intervals f1 2 d, 1g, f1, 1 1 dg, and f1 2 d, 1 1 dg. Which of these secant lines appears to have slope closest to that of the tangent line at x −1? ; The first person to explicitly formulate the ideas of limits and derivatives was Sir Isaac Newton in the 1660s. But Newton acknowledged that “If I have seen further than other men, it is because I have stood on the shoulders of giants.” Two of those giants were Pierre Fermat (1601–1665) and Newton’s mentor at Cambridge, Isaac Barrow (1630–1677). Newton was familiar with the methods that these men used to find tangent lines, and their methods played a role in Newton’s eventual formulation of calculus. Learn about these methods by researching on the Internet or reading one of the references listed here. Write an essay comparing the methods of either Fermat or Barrow to modern methods. In particular, use the method of Section 2.7 to find an equation of the tangent line to the curve y −x 3 1 2x at the point (1, 3) and show how either Fermat or Barrow would have solved the same problem. Although you used derivatives and they did not, point out similarities between the methods.

1. C. H. Edwards, The Historical Development of the Calculus (New York: Springer- Verlag, 1979), pp. 124, 132. WRITING PROJECT EARLY METHODS FOR FINDING TANGENTS
