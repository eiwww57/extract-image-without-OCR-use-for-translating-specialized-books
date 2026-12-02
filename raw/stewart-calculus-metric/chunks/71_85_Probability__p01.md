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
