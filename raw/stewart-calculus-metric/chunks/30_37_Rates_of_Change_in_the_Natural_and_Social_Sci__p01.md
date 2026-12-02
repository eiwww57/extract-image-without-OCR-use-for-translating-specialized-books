# 3.7 Rates of Change in the Natural and Social Sciences

(b) Another way of defining sec21x that is sometimes used is to say that y −sec21x &? sec y −x and 0 < y < , y ± y2. Show that, with this definition, d dx ssec21xd − 1 | x|sx 2 2 1 83. Derivatives of Inverse Functions Suppose that f is a oneto-one differentiable function and its inverse function f 21 is also differentiable. Use implicit differentiation to show that

s f 21d9sxd − 1 f 9s f 21sxdd

provided that the denominator is not 0.

84–86 Use the formula in Exercise 83. 84. If f s4d −5 and f 9s4d −2 3, find s f 21d9s5d. 85. If f sxd −x 1 e x, find s f 21d9s1d. 86. If f sxd −x 3 1 3 sin x 1 2 cos x, find s f 21d9s2d.

87. Suppose that f and t are differentiable functions and let hsxd −f sxdtsxd. Use logarithmic differentiation to derive the formula h9 −t ? f t21 ? f 9 1 s ln f d ? f t ? t9 88. Use the formula in Exercise 87 to find the derivative. (a) hsxd −x 3 | (b) hsxd −3x | (c) hsxd −ssin xdx 73. hstd −cot21std 1 cot21s1ytd

74. Rstd −arcsins1ytd 75. y −x sin21 x 1 s1 2 x 2 76. y −cos21ssin21 td 77. y −tan21S x aD 1 lnÎ x 2 a x 1 a 78. y −arctanÎ 1 2 x 1 1 x

79–80 Find f 9sxd. Check that your answer is reasonable by comparing the graphs of f and f 9.

79. f sxd −s1 2 x 2 arcsin x 80. f sxd −arctansx 2 2 xd

81. Prove the formula for sdydxdscos21xd by the same method as for sdydxdssin21xd.

82. (a) One way of defining sec21x is to say that y −sec21x &? sec y −x and 0 < y , y2 or < y , 3y2. Show that, with this definition,

d dx ssec21xd − 1 xsx 2 2 1 ;

Rates of Change in the Natural and Social Sciences We know that if y −fsxd, then the derivative dyydx can be interpreted as the rate of change of y with respect to x. In this section we examine some of the applications of this idea to physics, chemistry, biology, economics, and other sciences. Let’s recall from Section 2.7 the basic idea behind rates of change. If x changes from x1 to x2, then the change in x is Dx −x2 2 x1 and the corresponding change in y is Dy −fsx2d 2 fsx1d The difference quotient Dy Dx − fsx2d 2 fsx1d x2 2 x1 is the average rate of change of y with respect to x over the interval fx1, x2g and can be interpreted as the slope of the secant line PQ in Figure 1. Its limit as Dx l 0 is the derivative f9sx1d, which can therefore be interpreted as the instantaneous rate of change of y with respect to x or the slope of the tangent line at Psx1, fsx1dd. Using Leibniz notation, we write the process in the form dy dx −lim Dx l 0 Dy Dx 3.7

0 x y

Îy

⁄ P{⁄, ﬂ} Q{x™, ‡}

Îx x™ mPQ average rate of change m=fª(⁄)=instantaneous rate of change FIGURE 1

Whenever the function y −fsxd has a specific interpretation in one of the sciences, its derivative will have a specific interpretation as a rate of change. (As we discussed in Sec­ tion 2.7, the units for dyydx are the units for y divided by the units for x.) We now look at some of these interpretations in the natural and social sciences.

■ Physics If s −fstd is the position function of a particle that is moving in a straight line, then DsyDt represents the average velocity over a time period Dt, and v −dsydt represents the instantaneous velocity (the rate of change of displacement with respect to time). The instantaneous rate of change of velocity with respect to time is acceleration: astd −v9std −s99std. This was discussed in Sections 2.7 and 2.8, but now that we know the differentiation formulas, we are able to more easily solve problems involving the motion of objects.

EXAMPLE 1 The position of a particle is given by the equation s −fstd −t 3 2 6t 2 1 9t where t is measured in seconds and s in meters. (a) Find the velocity at time t. (b) What is the velocity after 2 s? After 4 s? (c) When is the particle at rest? (d) When is the particle moving forward (that is, in the positive direction)? (e) Draw a diagram to represent the motion of the particle. (f ) Find the total distance traveled by the particle during the first five seconds. (g) Find the acceleration at time t and after 4 s. (h) Graph the position, velocity, and acceleration functions for 0 < t < 5. (i) When is the particle speeding up? When is it slowing down?

SOLUTION (a) The velocity function is the derivative of the position function: s −fstd −t 3 2 6t 2 1 9t vstd −ds dt −3t 2 2 12t 1 9 (b) The velocity after 2 s means the instantaneous velocity when t −2, that is,

vs2d −ds dt Z t−2 −3s2d2 2 12s2d 1 9 −23 mys

The velocity after 4 s is vs4d −3s4d2 2 12s4d 1 9 −9 mys (c) The particle is at rest when vstd −0, that is, 3t 2 2 12t 1 9 −3st 2 2 4t 1 3d −3st 2 1dst 2 3d −0 and this is true when t −1 or t −3. Thus the particle is at rest after 1 s and after 3 s. (d) The particle moves in the positive direction when vstd . 0, that is, 3t 2 2 12t 1 9 −3st 2 1dst 2 3d . 0

This inequality is true when both factors are positive st . 3d or when both factors are negative st , 1d. Thus the particle moves in the positive direction in the time intervals t , 1 and t . 3. It moves backward (in the negative direction) when 1 , t , 3. (e) Using the information from part (d) we make a schematic sketch in Figure 2 of the motion of the particle back and forth along a line (the s-axis). (f ) Because of what we learned in parts (d) and (e), we need to calculate the distances traveled during the time intervals [0, 1], [1, 3], and [3, 5] separately. The distance traveled in the first second is | fs1d 2 fs0d| −|4 2 0| −4 m From t −1 to t −3 the distance traveled is | fs3d 2 fs1d| −|0 2 4| −4 m From t −3 to t −5 the distance traveled is | fs5d 2 fs3d| −|20 2 0| −20 m The total distance is 4 1 4 1 20 −28 m. (g) The acceleration is the derivative of the velocity function:

astd −d 2s dt 2 −dv dt −6t 2 12

as4d −6s4d 2 12 −12 mys2

(h) Figure 3 shows the graphs of s, v, and a. ( i) The particle speeds up when the velocity is positive and increasing (v and a are both positive) and also when the velocity is negative and decreasing (v and a are both negative). In other words, the particle speeds up when the velocity and acceleration have the same sign. (The particle is pushed in the same direction it is moving.) From Figure 3 we see that this happens when 1 , t , 2 and when t . 3. The particle slows down when v and a have opposite signs, that is, when 0 < t , 1 and when 2 , t , 3. Figure 4 summarizes the motion of the particle.

1 5

_5 √ s a

forward

slows down slows down backward

speeds up speeds up forward t 0

■ t=0 s=0 t=1 s=4 s t=3 s=0

FIGURE 2

25

_12 0 5 √ s a

FIGURE 3

FIGURE 4

EXAMPLE 2 If a rod or piece of wire is homogeneous, then its linear density is uniform and is defined as the mass per unit length s −myld and measured in kilograms per meter. Suppose, however, that the rod is not homogeneous but that its mass measured from its left end to a point x is m −fsxd, as shown in Figure 5.

x¡ x™ This part of the rod has mass ƒ. x

The mass of the part of the rod that lies between x −x1 and x −x2 is given by Dm −fsx2d 2 fsx1d, so the average density of that part of the rod is

average density −Dm Dx − fsx2d 2 fsx1d x2 2 x1

If we now let Dx l 0 (that is, x2 l x1), we are computing the average density over smaller and smaller intervals. The linear density  at x1 is the limit of these average densities as Dx l 0 ; that is, the linear density is the rate of change of mass with respect to length. Symbolically,

 −lim Dx l 0 Dm Dx −dm dx

Thus the linear density of the rod is the derivative of mass with respect to length. For instance, if m −fsxd −sx , where x is measured in meters and m in kilograms, then the average density of the part of the rod given by 1 < x < 1.2 is

Dm Dx − fs1.2d 2 fs1d 1.2 2 1 −s1.2 2 1 0.2 < 0.48 kgym

while the density right at x −1 is

 −dm dx Z x−1 − 1 2sx Z x−1 −0.50 kgym ■

EXAMPLE 3 A current exists whenever electric charges move. Figure 6 shows part of a wire and electrons moving through a plane surface, shaded red. If DQ is the net charge that passes through this surface during a time period Dt, then the average current during this time interval is defined as

average current −DQ Dt −Q2 2 Q1 t2 2 t1 If we take the limit of this average current over smaller and smaller time intervals, we get what is called the current I at a given time t1:

I −lim Dt l 0 DQ Dt −dQ dt

Thus the current is the rate at which charge flows through a surface. It is measured in units of charge per unit time (often coulombs per second, called amperes). ■ FIGURE 5

FIGURE 6

Velocity, density, and current are not the only rates of change that are important in physics. Others include power (the rate at which work is done), the rate of heat flow, temperature gradient (the rate of change of temperature with respect to position), and the rate of decay of a radioactive substance in nuclear physics.

■ Chemistry

EXAMPLE 4 A chemical reaction results in the formation of one or more substances (called products) from one or more starting materials (called reactants). For instance, the “equation” 2H2 1 O2 l 2H2O indicates that two molecules of hydrogen and one molecule of oxygen form two molecules of water. Let’s consider the reaction A 1 B l C where A and B are the reactants and C is the product. The concentration of a reactant A is the number of moles (1 mole −6.022 3 10 23 molecules) per liter and is denoted by fAg. The concentration varies during a reaction, so fAg, fBg, and fCg are all functions of time std. The average rate of reaction of the product C over a time interval t1 < t < t2 is

DfCg Dt −fCgst2d 2 fCgst1d t2 2 t1

But chemists are interested in the instantaneous rate of reaction because it gives information about the mechanism of the chemical reaction. The instantaneous rate of reaction is obtained by taking the limit of the average rate of reaction as the time interval Dt approaches 0 :

rate of reaction −lim Dt l 0 DfCg Dt −dfCg dt

Since the concentration of the product increases as the reaction proceeds, the derivative dfCg ydt will be positive, and so the rate of reaction of C is positive. The concentrations of the reactants, however, decrease during the reaction, so, to make the rates of reaction of A and B positive numbers, we put minus signs in front of the derivatives dfAg ydt and dfBg ydt. Since fAg and fBg each decrease at the same rate that fCg increases, we have

rate of reaction −dfCg dt −2 dfAg dt −2 dfBg dt

More generally, it turns out that for a reaction of the form aA 1 bB l cC 1 dD

we have

2 1 a dfAg dt −2 1 b dfBg dt −1 c dfCg dt −1 d dfDg dt

The rate of reaction can be determined from data and graphical methods. In some cases there are explicit formulas for the concentrations as functions of time that enable us to compute the rate of reaction (see Exercise 26). ■

EXAMPLE 5 One of the quantities of interest in thermodynamics is compressibility. If a given substance is kept at a constant temperature, then its volume V depends on its pressure P. We can consider the rate of change of volume with respect to pressure— namely, the derivative dVydP. As P increases, V decreases, so dVydP , 0. The compressibility is defined by introducing a minus sign and dividing this derivative by the volume V:

isothermal compressibility − −2 1 V dV dP

Thus  measures how fast, per unit volume, the volume of a substance decreases as the pressure on it increases at constant temperature. For instance, the volume V (in cubic meters) of a sample of air at 258C was found to be related to the pressure P (in kilopascals) by the equation

V −5.3 P

The rate of change of V with respect to P when P −50 kPa is

dV dP Z P−50 −2 5.3 P 2 Z P−50

−2 5.3 2500 −20.00212 m3ykPa

The compressibility at that pressure is

 −2 1 V dV dP Z P−50 −0.00212 5.3 50 −0.02 sm3ykPadym3 ■

■ Biology

EXAMPLE 6 Let n −fstd be the number of individuals in an animal or plant popu­la­ tion at time t. The change in the population size between the times t −t1 and t −t2 is Dn −fst2d 2 fst1d, and so the average rate of growth during the time period t1 < t < t2 is

average rate of growth −Dn Dt − fst2d 2 fst1d t2 2 t1

The instantaneous rate of growth is obtained from this average rate of growth by letting the time period Dt approach 0:

growth rate −lim Dt l 0 Dn Dt −dn dt

Strictly speaking, this is not quite accurate because the actual graph of a population function n −fstd would be a step function that is discontinuous whenever a birth or death occurs and therefore not differentiable. However, for a large animal

or plant population, we can replace the graph by a smooth approximating curve as in Figure 7.

t n

0

To be more specific, consider a population of bacteria in a homogeneous nutrient medium. Suppose that by sampling the population at certain intervals it is determined that the population doubles every hour. If the initial population is n0 and the time t is measured in hours, then fs1d −2fs0d −2n0

fs2d −2fs1d −22n0

fs3d −2fs2d −23n0 and, in general, fstd −2tn0 The population function is n −n02t. In Section 3.4 we showed that

d dx sbxd −b x ln b

So the rate of growth of the bacteria population at time t is

dn dt −d dt sn0 2td −n0 2t ln 2

For example, suppose that we start with an initial population of n0 −100 bacteria. Then the rate of growth after 4 hours is

dn dt Z t−4 −100 24 ln 2 −1600 ln 2 < 1109

This means that, after 4 hours, the bacteria population is growing at a rate of about 1109 bacteria per hour. ■ FIGURE 7 A smooth curve approximating a growth function

Science Photo Library / Alamy Stock Photo E. coli bacteria measure about 2 micrometers (mm) long and 0.75 mm wide. The image was produced with a scanning electron microscope.

EXAMPLE 7 When we consider the flow of blood through a blood vessel, such as a vein or artery, we can model the shape of the blood vessel by a cylindrical tube with radius R and length l as illustrated in Figure 8.

R r

l

Because of friction at the walls of the tube, the velocity v of the blood is greatest along the central axis of the tube and decreases as the distance r from the axis increases until v becomes 0 at the wall. The relationship between v and r is given by the law of laminar flow, which was experimentally derived by the French physicist Jean Léonard Marie Poiseuille in 1838. This law states that

1 v − P 4l sR2 2 r 2d

where  is the viscosity of the blood and P is the pressure difference between the ends of the tube. If P and l are constant, then v is a function of r with domain f0, Rg. The average rate of change of the velocity as we move from r −r1 outward to r −r2 is given by Dv Dr −vsr2d 2 vsr1d r2 2 r1

and if we let Dr l 0, we obtain the velocity gradient, that is, the instantaneous rate of change of velocity with respect to r :

velocity gradient −lim Dr l 0 Dv Dr −dv dr

Using Equation 1, we obtain

dv dr − P 4l s0 2 2rd −2 Pr 2l

For one of the smaller human arteries we can take  −0.027, R −0.008 cm, l −2 cm, and P −4000 dynesycm2, which gives

v − 4000 4s0.027d2 s0.000064 2 r 2d < 1.85 3 104s6.4 3 1025 2 r 2d

At r −0.002 cm the blood is flowing at a speed of vs0.002d < 1.85 3 104s64 3 1026 2 4 3 1026d −1.11 cmys

and the velocity gradient at that point is

dv dr Z r−0.002 −2 4000s0.002d 2s0.027d2 < 274 scmysdycm

To get a feeling for what this statement means, let’s change our units from centimeters FIGURE 8 Blood flow in an artery

For more detailed information, see W. Nichols, M. O’Rourke, and C. Vlachopoulos (eds.), McDonald’s Blood Flow in Arteries: Theoretical, Experimental, and Clinical Principles, 6th ed. (Boca Raton, FL, 2011).

to micrometers (1 cm −10,000 mm). Then the radius of the artery is 80 mm. The velocity at the central axis is 11,850 mmys, which decreases to 11,110 mmys at a distance of r −20 mm. The fact that dvydr −274 (mmys)ymm means that, when r −20 mm, the velocity is decreasing at a rate of about 74 mmys for each micrometer that we proceed away from the center. ■

■ Economics

EXAMPLE 8 Suppose Csxd is the total cost that a company incurs in producing x units of a certain commodity. The function C is called a cost function. If the number of items produced is increased from x1 to x2, then the additional cost is DC −Csx2d 2 Csx1d, and the average rate of change of the cost is

DC Dx −Csx2d 2 Csx1d x2 2 x1 −Csx1 1 Dxd 2 Csx1d Dx

The limit of this quantity as Dx l 0, that is, the instantaneous rate of change of cost with respect to the number of items produced, is called the marginal cost by economists:

marginal cost −lim Dx l 0 DC Dx −dC dx

[Since x often takes on only integer values, it may not make literal sense to let Dx approach 0, but we can always replace Csxd by a smooth approximating function as in Example 6.] Taking Dx −1 and n large (so that Dx is small compared to n), we have

C9snd < Csn 1 1d 2 Csnd

Thus the marginal cost of producing n units is approximately equal to the cost of producing one more unit [the sn 1 1dst unit]. It is often appropriate to represent a total cost function by a polynomial

Csxd −a 1 bx 1 cx 2 1 dx 3

where a represents the overhead cost (rent, heat, maintenance) and the other terms represent the cost of raw materials, labor, and so on. (The cost of raw materials may be proportional to x, but labor costs might depend partly on higher powers of x because of overtime costs and inefficiencies involved in large-scale operations.) For instance, suppose a company has estimated that the cost (in dollars) of pro­ ducing x items is

Csxd −10,000 1 5x 1 0.01x 2

Then the marginal cost function is

C9sxd −5 1 0.02x

The marginal cost at the production level of 500 items is

C9s500d −5 1 0.02s500d −$15yitem

This gives the rate at which costs are increasing with respect to the production level when x −500 and predicts the cost of the 501st item. The actual cost of producing the 501st item is Cs501d 2 Cs500d −f10,000 1 5s501d 1 0.01s501d2g − 2 f10,000 1 5s500d 1 0.01s500d2g −$15.01 Notice that C9s500d < Cs501d 2 Cs500d. ■

Economists also study marginal demand, marginal revenue, and marginal profit, the derivatives of the demand, revenue, and profit functions. These will be considered in Chapter 4 after we have developed techniques for finding the maximum and minimum values of functions.

■ Other Sciences Rates of change occur in all the sciences. A geologist is interested in knowing the rate at which an intruded body of molten rock cools by conduction of heat into surrounding rocks. An engineer wants to know the rate at which water flows out of a reservoir. An urban geographer is interested in the rate of change of the population density in a city as the distance from the city center increases. A meteorologist is concerned with the rate of change of atmospheric pressure with respect to height (see Exercise 3.8.19). In psychology, those interested in learning theory study the learning curve, which graphs the performance Pstd of someone learning a skill as a function of the training time t. Of particular interest is the rate at which performance improves as time passes, that is, dPydt. Psychologists have also studied the phenomenon of memory and have developed models for the rate of memory retention (see Exercise 42). They also study the difficulty involved in performing certain tasks and the rate at which difficulty increases when a given parameter is changed (see Exercise 43). In sociology, differential calculus is used in analyzing the spread of rumors (or innovations or fads or fashions). If pstd denotes the proportion of a population that knows a rumor by time t, then the derivative dpydt represents the rate of spread of the rumor (see Exercise 3.4.90).
