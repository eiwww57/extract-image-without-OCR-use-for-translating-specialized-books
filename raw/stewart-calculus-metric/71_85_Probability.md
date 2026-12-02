# 8.5 Probability

19. Pareto’s Law of Income states that the number of people with incomes between x −a and x −b is N −yb a Ax2k dx , where A and k are constants with A . 0 and k . 1. The average income of these people is

x −1 N y b a Ax 12k dx

Calculate x. 20. A hot, wet summer is causing a mosquito population explo­ sion in a lake resort area. The number of mosquitoes is increasing at an estimated rate of 2200 1 10e0.8t per week (where t is measured in weeks). By how much does the mos­ quito population increase between the fifth and ninth weeks of summer? 21. Use Poiseuille’s Law to calculate the rate of flow in a small human artery where we can take  −0.027, R −0.008 cm, l −2 cm, and P −4000 dynesycm2. 22. High blood pressure results from constriction of the arteries. To maintain a normal flow rate (flux), the heart has to pump harder, thus increasing the blood pressure. Use Poiseuille’s Law to show that if R0 and P0 are normal values of the radius and pressure in an artery and the constricted values are R and P, then for the flux to remain constant, P and R are related by the equation

P P0 −S R0 RD 4

Deduce that if the radius of an artery is reduced to three-fourths of its former value, then the pressure is more than tripled. 23. A particular dye dilution method measures cardiac output with 6 mg of dye. The dye concentrations, in mgyL, are mod­ eled by cstd −20te20.6t, 0 < t < 10, where t is measured in seconds. Find the cardiac output. 24. After a 5.5-mg injection of dye, the readings of dye concen­ tra­tion, in mgyL, at two-second intervals are as shown in the table. Use Simpson’s Rule to estimate the cardiac output.

t | cstd | t | cstd

0 | 0.0 | 10 | 4.3 2 | 4.1 | 12 | 2.5 4 | 8.9 | 14 | 1.2 6 | 8.5 | 16 | 0.2 8 6.7

25. The graph of the concentration function cstd is shown after a 7-mg injection of dye into an atrium of a heart. Use Simpson’s Rule to estimate the cardiac output.

0 y

t (seconds) 4 6

2

2 | 4 | 6 | 8 | 10 | 12 | 14 (mg/L) 8

Probability ■ Probability Density Functions Calculus plays a role in the analysis of random behavior. Suppose we consider the choles­terol level of a person chosen at random from a certain age group, or the height of an adult female chosen at random, or the lifetime of a randomly chosen battery of a cer­ tain type. Such quantities are called continuous random variables because their values actually range over an interval of real numbers, although they might be measured or recorded only to the nearest integer. We might want to know the probability that a blood cholesterol level is greater than 250, or the probability that the height of an adult female is between 150 and 180 centimeters, or the probability that the battery we are buying lasts between 100 and 200 hours. If X represents the lifetime of that type of battery, we denote this last probability as follows: Ps100 < X < 200d According to the frequency interpretation of probability, this number is the long-run pro­ portion of all batteries of the specified type whose lifetimes are between 100 and 200 hours. Since it represents a proportion, the probability naturally falls between 0 and 1. 8.5

Every continuous random variable X has a probability density function f. This means that the probability that X lies between a and b is found by integrating f from a to b:

1 Psa < X < bd −y b a fsxd dx

For example, Figure 1 shows the graph of a model for the probability density function f for a random variable X defined to be the height in inches of an adult female in the United States (according to data from the National Health Survey). The probability that the height of a woman chosen at random from this population is between 150 and 180 centimeters is equal to the area under the graph of f from 150 to 180.

x y

0 | 150 | 165 | 180 y=ƒ area=probability that the height of a woman is between 150 and 180 centimeters

In general, the probability density function f of a random variable X satisfies the con­ di­tion fsxd > 0 for all x. Because probabilities are measured on a scale from 0 to 1, it follows that

2 y ` 2` fsxd dx −1

EXAMPLE 1 Let fsxd −0.006xs10 2 xd for 0 < x < 10 and fsxd −0 for all other values of x. (a) Verify that f is a probability density function. (b) Find Ps4 < X < 8d. SOLUTION (a) For 0 < x < 10 we have 0.006xs10 2 xd > 0, so fsxd > 0 for all x. We also need to check that Equation 2 is satisfied:

y ` 2` fsxd dx −y 10 0 0.006xs10 2 xd dx −0.006 y 10 0 s10x 2 x 2d dx −0.006f5x 2 2 1 | 3 x 3g0 | 10 −0.006(500 2 1000 | 3 ) −1

Therefore f is a probability density function. (b) The probability that X lies between 4 and 8 is

Ps4 < X < 8d −y | 4 fsxd dx −0.006 y | 8 | 8 4 s10x 2 x 2d dx −0.006f5x 2 2 1 | 3 x 3g4 | 8 −0.544  n Note that we always use intervals of values when working with probability density functions. We wouldn’t, for instance, use a density function to find the probability that X equals a.

FIGURE 1 Probability density function for the height of an adult female

EXAMPLE 2 Phenomena such as waiting times and equipment failure times are commonly modeled by exponentially decreasing probability density functions. Find the exact form of such a function.

SOLUTION Think of the random variable as being the time you wait on hold before a customer service agent answers your phone call. So instead of x, let’s use t to represent time, in minutes. If f is the probability density function and you call at time t −0, then, from Definition 1, y 2 0 fstd dt represents the probability that an agent answers within the first two minutes and y5 4 fstd dt is the probability that your call is answered during the fifth minute. It’s clear that fstd −0 for t , 0 (the agent can’t answer before you place the call). For t . 0 we are told to use an exponentially decreasing function, that is, a function of the form fstd −Ae2ct, where A and c are positive constants. Thus fstd −H 0 Ae2ct if t , 0 if t > 0

We use Equation 2 to determine the value of A:

1 −y ` 2` fstd dt −y | 2` fstd dt 1 y | 0 ` 0 fstd dt

−y ` 0 Ae2ct dt −lim x l ` y x 0 Ae2ct dt

−lim x l ` F2 A c e2ctG 0 x −lim x l ` A c s1 2 e2cxd

−A c

Therefore Ayc −1 and so A −c. Thus every exponential density function has the form fstd −H 0 ce2ct if t , 0 if t > 0

A typical graph is shown in Figure 2. ■

■ Average Values Suppose you’re waiting for a company to answer your phone call and you wonder how long, on average, you can expect to wait. Let fstd be the corresponding density function, where t is measured in minutes, and think of a sample of N people who have called this company. Most likely, none of them had to wait more than an hour, so let’s restrict our attention to the interval 0 < t < 60. Let’s divide that interval into n intervals of length Dt and endpoints 0, t1, t2, . . . , tn −60. (Think of Dt as lasting a minute, or half a minute, or 10 seconds, or even a second.) The probability that somebody’s call gets answered dur­ ing the time period from ti21 to ti is the area under the curve y −fstd from ti21 to ti , which is approximately equal to fstid Dt. (This is the area of the approximating rectangle in Fig­ure 3, where ti is the midpoint of the interval.) Since the long-run proportion of calls that get answered in the time period from ti21 to ti is fstid Dt, we expect that, out of our sample of N callers, the number whose call was answered in that time period is approximately N fstid Dt and the time that each waited is about ti. Therefore the total time they waited is the product of these numbers: FIGURE 2 An exponential density function 0 f(t)= 0 ce_ct if t<0 if t˘0

t y c

FIGURE 3 0 | t | ti ti y=f(t)

t y

Ît

ti-1

approximately tifN fstid Dtg. Adding over all such intervals, we get the approximate total of everybody’s waiting times: o n

i−1 Nti fstid Dt

If we now divide by the number of callers N, we get the approximate average waiting time: o n

i−1 ti fstid Dt

We recognize this as a Riemann sum for the function t fstd. As the time interval shrinks (that is, Dt l 0 and n l `), this Riemann sum approaches the integral

y 60 0 t fstd dt

This integral is called the mean waiting time. In general, the mean of any probability density function f is defined to be

 −y ` 2` x fsxd dx

The mean can be interpreted as the long-run average value of the random variable X. It can also be interpreted as a measure of centrality of the probability density function. The expression for the mean resembles an integral we have seen before. If 5 is the region that lies under the graph of f, we know from Formula 8.3.8 that the x-coordinate of the centroid of 5 is

x − y ` 2` x fsxd dx y ` 2` fsxd dx −y ` 2` x fsxd dx −

because of Equation 2. So a thin plate in the shape of 5 balances at a point on the vertical line x −. (See Figure 4.)

EXAMPLE 3 Find the mean of the exponential distribution of Example 2: fstd −H 0 ce2ct if t , 0 if t > 0

SOLUTION According to the definition of a mean, we have

 −y ` 2` t fstd dt −y ` 0 tce2ct dt

To evaluate this integral we use integration by parts, with u −t and dv −ce2ct dt, so du −dt and v −2e2ct:

y ` 0 tce2ct dt −lim x l ` y x 0 tce2ct dt −lim x l ` S2te2ctg x | 0 1 y | x 0 e2ct dtD −lim x l `S2xe2cx 1 1 c 2 e2cx c D −1 c (The limit of the first term is 0 by l’Hospital’s Rule.) It is traditional to denote the mean by the Greek letter  (mu).

FIGURE 4 5 balances at a point on the line x − 0 m y=ƒ x=m T

t y

The mean is  −1yc, so we can rewrite the probability density function as fstd −H 0 21e2ty if t , 0 if t > 0 n

EXAMPLE 4 Suppose the average waiting time for a customer’s call to be answered by a customer service agent is five minutes. (a) Find the probability that a call is answered during the first minute, assuming that an exponential distribution is appropriate. (b) Find the probability that a customer waits on hold for more than five minutes before the call is answered.

SOLUTION (a) We are given that the mean of the exponential distribution is  −5 min and so, from the result of Example 3, we know that the probability density function is fstd −H 0 0.2e2ty5 if t , 0 if t > 0

where t is measured in minutes. Thus the probability that a call is answered during the first minute is Ps0 < T < 1d −y 1 0 fstd dt −y 1 0 0.2e2ty5 dt −0.2s25de2ty5g 0 1

−1 2 e21y5 < 0.1813 So about 18% of customers’ calls are answered during the first minute. (b) The probability that a customer waits on hold more than five minutes is

PsT . 5d −y ` 5 fstd dt −y ` 5 0.2e2ty5 dt

−lim x l ` y 5 0.2e2ty5 dt −lim | x | x l ` se21 2 e2xy5d

−1 e 2 0 < 0.368

About 37% of customers wait on hold more than five minutes before their calls are answered. ■

Notice the result of Example 4(b): even though the mean waiting time is 5 minutes, only 37% of callers wait more than 5 minutes. The reason is that some callers have to wait much longer (maybe 10 or 15 minutes), and this brings up the average. Another measure of centrality of a probability density function is the median. That is a number m such that half the callers have a waiting time less than m and the other callers have a waiting time longer than m. In general, the median of a probability density func­ tion is the number m such that y ` m fsxd dx −1 2

This means that half the area under the graph of f lies to the right of m. In Exercise 9 you are asked to show that the median waiting time for the company described in Example 4 is approximately 3.5 minutes.

■ Normal Distributions Many important random phenomena — such as test scores on aptitude tests, heights and weights of individuals from a homogeneous population, annual rainfall in a given location — are modeled by a normal distribution. This means that the probability den­ sity function of the random variable X is a member of the family of functions

3 fsxd − 1 s2 e2sx2d2ys2 2d You can verify that the mean for this function is . The positive constant  is called the stan­dard deviation; it measures how spread out the values of X are. From the bellshaped graphs of members of the family in Figure 5, we see that for small values of  the values of X are clustered about the mean, whereas for larger values of  the values of X are more spread out. Statisticians have methods for using sets of data to estimate  and .

x y

0 m 1 2

s=2 s=1 s=

The factor 1y(s2 ) is needed to make f a probability density function. In fact, it can be verified using the methods of multivariable calculus (see Exercise 15.3.48) that

y ` 2` 1 s2 e2sx2d2ys2 2d dx −1

EXAMPLE 5 Intelligence Quotient (IQ) scores are distributed normally with mean 100 and standard deviation 15. (Figure 6 shows the corresponding probability density function.) (a) What percentage of the population has an IQ score between 85 and 115? (b) What percentage of the population has an IQ above 140?

SOLUTION (a) Since IQ scores are normally distributed, we use the probability density function given by Equation 3 with  −100 and  −15:

Ps85 < X < 115d −y 115 85 1 15s2 e2sx2100d2ys2?152d dx

Recall from Section 7.5 that the function y −e2x2 doesn’t have an elementary antiderivative, so we can’t evaluate the integral exactly. But we can use the numerical integration capability of a calculator or computer (or the Midpoint Rule or Simpson’s Rule) to estimate the integral. Doing so, we find that Ps85 < X < 115d < 0.68 So about 68% of the population has an IQ score between 85 and 115, that is, within one standard deviation of the mean. The standard deviation is denoted by the lowercase Greek letter  (sigma).

FIGURE 5 Normal distributions

x y

0 60 0.01

80 100 120 140 0.02

FIGURE 6

(b) The probability that the IQ score of a person chosen at random is more than 140 is

PsX . 140d −y ` 140 1 15s2 e2sx2100d2y450 dx To avoid the improper integral we could approximate it by the integral from 140 to 200. (It’s quite safe to say that people with an IQ over 200 are extremely rare.) Then PsX . 140d < y 200 140 1 15s2 e2sx2100d2y450 dx < 0.0038 Therefore about 0.4% of the population has an IQ score over 140. ■

8.5 Exercises

1. Let f sxd be the probability density function for the lifetime of a manufacturer’s highest quality car tire, where x is mea­ sured in kilometers. Explain the meaning of each integral. (a) y 65,000 50,000 f sxd dx (b) y ` 40,000 f sxd dx

2. Let f std be the probability density function for the time it takes you to drive to school, where t is measured in minutes. Express the following probabilities as integrals. (a) The probability that you drive to school in less than 15 minutes (b) The probability that it takes you more than half an hour to get to school 3. Let f sxd −30x 2s1 2 xd2 for 0 < x < 1 and f sxd −0 for all other values of x. (a) Verify that f is a probability density function. (b) Find P(X < 1 3). 4. The density function

f sxd − e32x s1 1 e32xd2 is an example of a logistic distribution. (a) Verify that f is a probability density function. (b) Find P(3 < X < 4d. (c) Graph f. What does the mean appear to be? What about the median? 5. Let f sxd −cys1 1 x 2d. (a) For what value of c is f a probability density function? (b) For that value of c, find Ps21 , X , 1d. 6. Let f sxd −ks3x 2 x 2d if 0 < x < 3 and f sxd −0 if x , 0 or x . 3. (a) For what value of k is f a probability density function? (b) For that value of k, find PsX . 1d. (c) Find the mean.

7. A spinner from a board game randomly indicates a real number between 0 and 10. The spinner is fair in the sense that it indicates a number in a given interval with the same ; probability as it indicates a number in any other interval of the same length. (a) Explain why the function f sxd −H 0.1 0 if 0 < x < 10 if x , 0 or x . 10

is a probability density function for the spinner’s values. (b) What does your intuition tell you about the value of the mean? Check your guess by evaluating an integral. 8. (a) Explain why the function whose graph is shown is a proba­bility density function. (b) Use the graph to find the following probabilities: (i) PsX , 3d (ii) Ps3 < X < 8d (c) Calculate the mean.

y=ƒ

4 | 6 | 8 | 10 | x y

0 2 0.1 0.2

9. Show that the median waiting time for a phone call to the company described in Example 4 is about 3.5 minutes. 10. (a) A type of light bulb is labeled as having an average life­ time of 1000 hours. It’s reasonable to model the prob­ ability of failure of these bulbs by an exponential density function with mean  −1000. Use this model to find the probability that a bulb (i) fails within the first 200 hours, (ii) burns for more than 800 hours. (b) What is the median lifetime of these light bulbs? 11. An online retailer has determined that the average time for credit card transactions to be electronically approved is 1.6 seconds. (a) Use an exponential density function to find the probability that a customer waits less than a second for credit card approval.

17. The speeds of vehicles on a highway with speed limit 100 kmyh are normally distributed with mean 112 kmyh and standard deviation 8 kmyh. (a) What is the probability that a randomly chosen vehicle is traveling at a legal speed? (b) If police are instructed to ticket motorists driving 125 kmyh or more, what percentage of motorists are targeted?

18. Show that the probability density function for a normally dis­ tributed random variable has inflection points at x − 6 .

19. For any normal distribution, find the probability that the random variable lies within two standard deviations of the mean.

20. The standard deviation for a random variable with probability density function f and mean  is defined by  −Fy ` 2` sx 2 d2f sxd dxG 1y2

Find the standard deviation for an exponential density func­ tion with mean .

21. The hydrogen atom is composed of one proton in the nucleus and one electron, which moves about the nucleus. In the quantum theory of atomic structure, it is assumed that the electron does not move in a well-defined orbit. Instead, it occupies a state known as an orbital, which may be thought of as a “cloud” of negative charge surrounding the nucleus. At the state of lowest energy, called the ground state, or 1s-orbital, the shape of this cloud is assumed to be a sphere centered at the nucleus. This sphere is described in terms of the probability density function

psrd − 4 a0 3 r 2e22rya0 r > 0

where a0 is the Bohr radius sa0 < 5.59 3 10211 md. The integral

Psrd −y | 0 4 | r a0 3 s 2e22sya0 ds

gives the probability that the electron will be found within the sphere of radius r meters centered at the nucleus. (a) Verify that psrd is a probability density function. (b) Find limr l ` psrd. For what value of r does psrd have its maximum value? (c) Graph the density function. (d) Find the probability that the electron will be within the sphere of radius 4a0 centered at the nucleus. (e) Calculate the mean distance of the electron from the nucleus in the ground state of the hydrogen atom. ; (b) Find the probability that a customer waits more than 3 seconds. (c) What is the minimum approval time for the slowest 5% of transactions?

12. The time between infection and the display of symptoms for streptococcal sore throat is a random variable whose probability density function can be approximated by f std − 1 15,676 t 2e20.05t if 0 < t < 150 and f std −0 otherwise (t measured in hours). (a) What is the probability that an infected patient will display symptoms within the first 48 hours? (b) What is the probability that an infected patient will not display symptoms until after 36 hours? Source: Adapted from P. Sartwell, “The Distribution of Incubation Periods of Infectious Disease,” American Journal of Epidemiology 141 (1995): 386–94.

13. REM sleep is the phase of sleep when most active dreaming occurs. In a study, the amount of REM sleep during the first four hours of sleep was described by a random variable T with probability density function

f std −µ 1 1600t if 0 < t < 40 20 2 | 1 | 1600t if 40 , t < 80 | 1

0 otherwise

where t is measured in minutes. (a) What is the probability that the amount of REM sleep is between 30 and 60 minutes? (b) Find the mean amount of REM sleep.

14. According to the National Health Survey, the heights of adult males in the United States are normally distributed with mean 175 centimeters and standard deviation 7 centimeters. (a) What is the probability that an adult male chosen at random is between 165 centimeters and 185 centimeters tall? (b) What percentage of the adult male population is more than 180 centimeters tall?

15. The “Garbage Project” at the University of Arizona reports that the amount of paper discarded by households per week is normally distributed with mean 4.3 kg and standard deviation 1.9 kg. What percentage of households throw out at least 5 kg of paper a week?

16. Boxes are labeled as containing 500 g of cereal. The machine filling the boxes produces weights that are nor­mally distrib­ uted with standard deviation 12 g. (a) If the target weight is 500 g, what is the probability that the machine produces a box with less than 480 g of cereal? (b) Suppose a law states that no more than 5% of a manufacturer’s cereal boxes may contain less than the stated weight of 500 g. At what target weight should the manufacturer set its filling machine?

8 REVIEW

CONCEPT CHECK

1. (a) How is the length of a curve defined? (b) Write an expression for the length of a smooth curve given by y −f sxd, a < x < b. (c) What if x is given as a function of y ?

2. (a) Write an expression for the surface area of the surface obtained by rotating the curve y −f sxd, a < x < b, about the x-axis. (b) What if x is given as a function of y? (c) What if the curve is rotated about the y-axis?

3. Describe how we can find the hydrostatic force against a vertical wall submersed in a fluid.

4. (a) What is the physical significance of the center of mass of a thin plate? (b) If the plate lies between y −f sxd and y −0, where a < x < b, write expressions for the coordinates of the center of mass.

5. What does the Theorem of Pappus say? 6. Given a demand function psxd, explain what is meant by the consumer surplus when the amount of a commodity currently available is X and the current selling price is P. Illustrate with a sketch.

7. (a) What is cardiac output? (b) Explain how the cardiac output can be measured by the dye dilution method.

8. What is a probability density function? What properties does such a function have?

9. Suppose f sxd is the probability density function for the mass of a female college student, where x is measured in kilograms. (a) What is the meaning of the integral y60 0 f sxd dx ? (b) Write an expression for the mean of this density function. (c) How can we find the median of this density function?

10. What is a normal distribution? What is the significance of the standard deviation? Answers to the Concept Check are available at StewartCalculus.com.

Determine whether the statement is true or false. If it is true, explain why. If it is false, explain why or give an example that disproves the statement. 1. The arc lengths of the curves y −f sxd and y −f sxd 1 c for a < x < b are equal.

2. If the curve y −f sxd, a < x < b, lies above the x-axis and if c . 0, then the areas of the surfaces obtained by revolving y −f sxd and y −f sxd 1 c about the x-axis are equal.

3. If f sxd < tsxd for a < x < b, then the arc length of the curve y −f sxd for a < x < b is less than or equal to the arc length of the curve y −tsxd for a < x < b. 4. The length of the curve y −x 3, 0 < x < 1, is L −y | 0 s1 1 x 6 dx . | 1 5. If f is continuous, f s0d −0, and f s3d −4, then the arc length of the curve y −f sxd for 0 < x < 3 is at least 5.

6. The center of mass of a lamina of uniform density depends only on the shape of the lamina and not on .

7. Hydrostatic pressure on a dam depends only on the water level at the dam and not on the size of the reservoir created by the dam. 8. If f is a probability density function, then y ` 2` f sxd dx −1. TRUE-FALSE QUIZ

1–3 Find the length of the curve. 1. y −4sx 2 1d3y2, 1 < x < 4 2. y −2 ln(sin 1 2 x), y3 < x < 3. 12x −4y3 1 3y21, 1 < y < 3 4. (a) Find the length of the curve

y −x 4 16 1 1 2x 2 1 < x < 2

(b) Find the area of the surface obtained by rotating the curve in part (a) about the y-axis. EXERCISES

15–16 Find the centroid of the region bounded by the given curves. 15. y −1 2x, y −sx 16. y −sin x, y −0, x − y4, x −3 y4

17. Find the volume obtained when the circle of radius 1 with center s1, 0d is rotated about the y-axis. 18. Use the Theorem of Pappus and the fact that the volume of a sphere of radius r is 4 3 r 3 to find the centroid of the semi­- circular region bounded by the curve y −sr 2 2 x 2 and the x-axis. 19. The demand function for a commodity is given by p −2000 2 0.1x 2 0.01x 2 Find the consumer surplus when the sales level is 100. 20. After a 6-mg injection of dye into an atrium of a heart, the readings of dye concentration at two-second intervals are as shown in the table. Use Simpson’s Rule to estimate the car­ diac output.

t | cstd | t | cstd

0 | 0 | 14 | 4.7 2 | 1.9 | 16 | 3.3 4 | 3.3 | 18 | 2.1 6 | 5.1 | 20 | 1.1 8 | 7.6 | 22 | 0.5 10 | 7.1 | 24 | 0 12 5.8

21. (a) Explain why the function f sxd −H 20 sin x 10 if 0 < x < 10

0 if x , 0 or x . 10

is a probability density function. (b) Find PsX , 4d. (c) Calculate the mean. Is the value what you would expect? 22. Lengths of human pregnancies are normally distributed with mean 268 days and standard deviation 15 days. What per­cen­t­ age of pregnancies last between 250 days and 280 days? 23. The length of time spent waiting in line at a certain bank is modeled by an exponential density function with mean 8 minutes. (a) What is the probability that a customer is served in the first 3 minutes? (b) What is the probability that a customer has to wait more than 10 minutes? (c) What is the median waiting time? 5. Let C be the arc of the curve y −2ysx 1 1d from the point s0, 2d to (3, 1 2). Find a numerical approximation for each of the following, correct to four decimal places. (a) The length of C (b) The area of the surface obtained by rotating C about the x-axis (c) The area of the surface obtained by rotating C about the y-axis 6. (a) The curve y −x 2, 0 < x < 1, is rotated about the y-axis. Find the area of the resulting surface. (b) Find the area of the surface obtained by rotating the curve in part (a) about the x-axis. 7. Use Simpson’s Rule with n −10 to estimate the length of the sine curve y −sin x, 0 < x < . Round your answer to four decimal places. 8. (a) Set up, but do not evaluate, an integral for the area of the surface obtained by rotating the sine curve in Exercise 7 about the x-axis. (b) Evaluate your integral correct to four decimal places.

9. Find the length of the curve y −y x 1 sst 2 1 dt 1 < x < 16 10. Find the area of the surface obtained by rotating the curve in Exercise 9 about the y-axis. 11. A gate in an irrigation canal is constructed in the form of a trapezoid 1 m wide at the bottom, 2 m wide at the top, and 1 m high. It is placed vertically in the canal so that the water just covers the gate. Find the hydrostatic force on one side of the gate. 12. A trough is filled with water and its vertical ends have the shape of the parabolic region in the figure. Find the hydro­ static force on one end of the trough.

2 m 3 m

13–14 Find the centroid of the region shown. 13. (4, 2)

x y

0 14.

x y

0 8

_8 8

1. Find the area of the region S −hsx, yd | x > 0, y < 1, x 2 1 y 2 < 4yj. 2. Find the centroid of the region enclosed by the loop of the curve y 2 −x 3 2 x 4. 3. If a sphere of radius r is sliced by a plane whose distance from the center of the sphere is d, then the sphere is divided into two pieces called segments of one base (see the first figure). The corresponding surfaces are called spherical zones of one base. (a) Determine the surface areas of the two spherical zones indicated in the first figure. (b) Determine the approximate area of the Arctic Ocean by assuming that it is approxi­ mately circular in shape, with center at the North Pole and “circumference” at 75° north latitude. Use r −6370 km for the radius of the earth. (c) A sphere of radius r is inscribed in a right circular cylinder of radius r. Two planes per­ pendicular to the central axis of the cylinder and a distance h apart cut off a spherical zone of two bases on the sphere (see the second figure). Show that the surface area of the spherical zone equals the surface area of the region that the two planes cut off on the cylinder. (d) The Torrid Zone is the region on the surface of the earth that is between the Tropic of Cancer (23.45° north latitude) and the Tropic of Capricorn (23.45° south latitude). What is the area of the Torrid Zone?

r h d

4. (a) Show that an observer at height H above the north pole of a sphere of radius r can see a part of the sphere that has area 2 r 2H r 1 H

(b) Two spheres with radii r and R are placed so that the distance between their centers is d, where d . r 1 R. Where should a light be placed on the line joining the centers of the spheres in order to illuminate the largest total surface? 5. Suppose that the density of seawater, − szd, varies with the depth z below the surface. (a) Show that the hydrostatic pressure is governed by the differential equation

dP dz − szdt where t is the acceleration due to gravity. Let P0 and 0 be the pressure and density at z −0. Express the pressure at depth z as an integral. (b) Suppose the density of seawater at depth z is given by − 0e zyH, where H is a positive constant. Find the total force, expressed as an integral, exerted on a vertical circular port­ hole of radius r whose center is located at a distance L . r below the surface. 6. The figure shows a semicircle with radius 1, horizontal diameter PQ, and tangent lines at P and Q. At what height above the diameter should the horizontal line be placed so as to mini­ mize the shaded area? 7. Let P be a pyramid with a square base of side 2b and suppose that S is a sphere with its center on the base of P and S is tangent to all eight edges of P. Find the height of P. Then find the volume of the intersection of S and P. P Q

FIGURE FOR PROBLEM 6 Problems Plus

8. Consider a flat metal plate to be placed vertically underwater with its top 2 m below the sur­ face of the water. Determine a shape for the plate so that if the plate is divided into any num­ ber of horizontal strips of equal height, the hydrostatic force on each strip is the same. 9. A uniform disk with radius 1 m is to be cut by a line so that the center of mass of the smaller piece lies halfway along a radius. How close to the center of the disk should the cut be made? (Express your answer correct to two decimal places.) 10. A triangle with area 30 cm 2 is cut from a corner of a square with side 10 cm, as shown in the figure. If the centroid of the remaining region is 4 cm from the right side of the square, how far is it from the bottom of the square?

10 cm

11. In a famous 18th-century problem, known as Buffon’s needle problem, a needle of length h is dropped onto a flat surface (for example, a table) on which parallel lines L units apart, L > h, have been drawn. The problem is to determine the probability that the needle will come to rest intersecting one of the lines. Assume that the lines run east-west, parallel to the x-axis in a rectangular coordinate system (as in the figure). Let y be the distance from the “southern” end of the needle to the nearest line to the north. (If the needle’s southern end lies on a line, let y −0. If the needle happens to lie east-west, let the “western” end be the “southern” end.) Let be the angle that the needle makes with a ray extending eastward from the southern end. Then 0 < y < L and 0 < < . Note that the needle intersects one of the lines only when y , h sin . The total set of possibilities for the needle can be identified with the rectangular region 0 < y < L, 0 < < , and the proportion of times that the needle intersects a line is the ratio

area under y −h sin area of rectangle This ratio is the probability that the needle intersects a line. Find the probability that the needle will intersect a line if h −L . What if h −1 2L? 12. If the needle in Problem 11 has length h . L, it’s possible for the needle to intersect more than one line. (a) If L −4, find the probability that a needle of length 7 will intersect at least one line. [Hint: Proceed as in Problem 11. Define y as before; then the total set of possibilities for the needle can be identified with the same rectangular region 0 < y < L, 0 < < . What portion of the rectangle corresponds to the needle intersecting a line?] (b) If L −4, find the probability that a needle of length 7 will intersect two lines. (c) If 2L , h < 3L, find a general formula for the probability that the needle intersects three lines. 13. Find the centroid of the region enclosed by the ellipse x 2 1 sx 1 y 1 1d2 −1. y h sin ¨ ¨ h

L

π 2 π y

¨ L h

FIGURE FOR PROBLEM 11
