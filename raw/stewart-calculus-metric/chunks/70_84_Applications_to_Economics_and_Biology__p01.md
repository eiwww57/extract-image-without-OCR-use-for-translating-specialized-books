# 8.4 Applications to Economics and Biology

Applications to Economics and Biology

In this section we consider some applications of integration to economics (consumer surplus) and biology (blood flow, cardiac output). Additional applications are described in the exercises.

■ Consumer Surplus Recall from Section 4.7 that the demand function psxd is the price that a company can charge in order to sell x units of a commodity. Usually, selling larger quantities requires lowering prices, so the demand function is a decreasing function. The graph of a typical demand function, called a demand curve, is shown in Figure 1. If X is the amount of the commodity that can currently be sold, then P −psXd is the current selling price. At a given price, some consumers who buy a good would be willing to pay more; they benefit by not having to. The difference between what a consumer is willing to pay and what the consumer actually pays for a good is called the consumer surplus. By finding the total consumer surplus among all purchasers of a good, economists can assess the overall benefit of a market to society. To determine the total consumer surplus, we look at the demand curve and divide the interval f0, Xg into n subintervals, each of length Dx −Xyn, and let xi* −x i be the right 8.4

FIGURE 1 A typical demand curve 0 x p

P

X (X, P) p=p(x) DISCOVERY PROJECT COMPLEMENTARY COFFEE CUPS

Suppose you have a choice of two coffee cups of the type shown, one that bends outward and one inward, and you notice that they have the same height and their shapes fit together snugly. You wonder which cup holds more coffee. Of course you could fill one cup with water and pour it into the other one but, being a calculus student, you decide on a more mathematical approach. Ignoring the handles, you observe that both cups are surfaces of revolution, so you can think of the coffee as a volume of revolution.

Cup A Cup B x y

0 h

k x=k

A¡

x=f(y) A™

1. Suppose the cups have height h, cup A is formed by rotating the curve x −f syd about the y-axis, and cup B is formed by rotating the same curve about the line x −k. Find the value of k such that the two cups hold the same amount of coffee.

2. What does your result from Problem 1 say about the areas A1 and A2 shown in the figure?

3. Use Pappus’s Theorem to explain your result in Problems 1 and 2.

4. Based on your own measurements and observations, suggest a value for h and an equation for x −f syd and calculate the amount of coffee that each cup holds.

endpoint of the i th subinterval, as in Figure 2. According to the demand curve, xi21 units would be purchased at a price of psxi21d dollars per unit. To increase sales to xi units, the price would have to be lowered to psxid dollars. In this case, an additional Dx units would be sold (but no more). In general, the consumers who would have paid psx id dollars placed a high value on the product; they would have paid what it was worth to them. So in paying only P dollars they have saved an amount of

ssavings per unitdsnumber of unitsd −fpsx id 2 Pg Dx

Considering similar groups of willing consumers for each of the subintervals and adding the savings, we get the total savings:

o n

i−1 fpsxid 2 Pg Dx

(This sum corresponds to the area enclosed by the rectangles in Figure 2.) If we let n l `, this Riemann sum approaches the integral

1 y X 0 fpsxd 2 Pg dx

which gives the total consumer surplus for the commodity. It represents the amount of money saved by consumers in purchasing the commodity at price P, corresponding to an amount demanded of X. Figure 3 shows the interpretation of the consumer surplus as the area under the demand curve and above the line p −P.

EXAMPLE 1 The demand for a product, in dollars, is p −1200 2 0.2x 2 0.0001x 2

Find the consumer surplus when the sales level is 500.

SOLUTION Since the number of products sold is X −500, the corresponding price is P −1200 2 s0.2ds500d 2 s0.0001ds500d2 −1075

Therefore, from Definition 1, the total consumer surplus is y | 0 fpsxd 2 Pg dx −y | 500 | 500 0 s1200 2 0.2x 2 0.0001x 2 2 1075d dx −y 500 0 s125 2 0.2x 2 0.0001x 2d dx −125x 2 0.1x 2 2 s0.0001dS x 3 3DG 0 500

−s125ds500d 2 s0.1ds500d2 2 s0.0001ds500d3 3

−$33,333.33 |  | n

■ Blood Flow In Example 3.7.7 we discussed the law of laminar flow:

vsrd − P 4l sR2 2 r 2d 0 x p

P

⁄ | xi_1 xi | X (X, P) Îx -P p(x ) i

FIGURE 2

0 x p

(X, P) P

X p=p(x)

p=P consumer surplus

FIGURE 3

which gives the velocity v of blood that flows along a blood vessel with radius R and length l at a distance r from the central axis, where P is the pressure difference between the ends of the vessel and  is the viscosity of the blood. Now, in order to compute the rate of blood flow, or flux (volume per unit time), we consider smaller, equally spaced radii r1, r2, . . . . The approximate area of the ring (or washer) with inner radius ri21 and outer radius ri is 2 ri Dr where Dr −ri 2 ri21 (See Figure 4.) If Dr is small, then the velocity is almost constant throughout this ring and can be approximated by vsrid. Thus the volume of blood per unit time that flows across the ring is approximately s2 ri Drd vsrid −2 ri vsrid Dr and the total volume of blood that flows across a cross-section per unit time is about

o n

i−1 2 ri vsrid Dr

This approximation is illustrated in Figure 5. Notice that the velocity (and hence the volume per unit time) increases toward the center of the blood vessel. The approximation gets better as n increases. When we take the limit we get the exact value of the flux (or discharge), which is the volume of blood that passes a cross-section per unit time:

F −lim nl ` o n

i−1 2 ri vsrid Dr −y R 0 2 r vsrd dr

−y | 0 2 r P | R | 4l sR2 2 r 2d dr

− P 2l y | 0 sR2r 2 r 3d dr − P | R 2l FR2 r 2 2 2 r 4 4G r−0 r−R

− P 2l F R4 2 2 R4 4G − PR4 8l

The resulting equation 2 F − PR4 8l is called Poiseuille’s Law; it shows that the flux is proportional to the fourth power of the radius of the blood vessel.

■ Cardiac Output Figure 6 shows the human cardiovascular system. Blood returns from the body through the veins, enters the right atrium of the heart, and is pumped to the lungs through the pulmonary arteries for oxygenation. It then flows back into the left atrium through the pulmo­nary veins and then out to the rest of the body through the aorta. The cardiac output is the volume of blood pumped by the heart per unit time, that is, the rate of flow into the aorta. The dye dilution method is used to measure the cardiac output. Dye is injected into the right atrium and flows through the heart into the aorta. A probe inserted into the aorta mea­ sures the concentration of the dye leaving the heart at equally spaced times over a time interval f0, T g until the dye has cleared. Let cstd be the concentration of the dye at time t. If Îr ri

FIGURE 4

FIGURE 5

aorta vein

right atrium pulmonary arteries

left atrium pulmonary veins

pulmonary veins

vein pulmonary arteries

FIGURE 6

we divide f0, T g into subintervals of equal length Dt, then the amount of dye that flows past the measuring point during the subinterval from t −ti21 to t −ti is approximately sconcentrationdsvolumed −cstidsF Dtd where F is the rate of flow that we are trying to determine. Thus the total amount of dye is approximately

o n

i−1 cstidF Dt −F o n

i−1 cstid Dt

and, letting n l `, we find that the amount of dye is A −F y T 0 cstd dt Thus the cardiac output is given by

3 F − A y T 0 cstd dt

where the amount of dye A is known and the integral can be approximated from the con­ centration readings.

EXAMPLE 2 A 5-mg dose (called a bolus) of dye is injected into a patient’s right atrium. The concentration of the dye (in milligrams per liter) is measured in the aorta at one-second intervals as shown in the table. Estimate the cardiac output.

SOLUTION Here A −5, Dt −1, and T −10. We use Simpson’s Rule to approximate the integral of the concentration:

y 10 0 cstd dt < 1 3f0 1 4s0.4d 1 2s2.8d 1 4s6.5d 1 2s9.8d 1 4s8.9d

1 2s6.1d 1 4s4.0d 1 2s2.3d 1 4s1.1d 1 0g < 41.87 Thus Formula 3 gives the cardiac output to be

F − A y 10 0 cstd dt < 5 41.87 < 0.12 Lys −7.2 Lymin n t | cstd | t | cstd

0 | 0 | 6 | 6.1 1 | 0.4 | 7 | 4.0 2 | 2.8 | 8 | 2.3 3 | 6.5 | 9 | 1.1 4 | 9.8 | 10 | 0 5 8.9

8.4 Exercises

1. The marginal cost function C9sxd was defined to be the derivative of the cost function. (See Sections 3.7 and 4.7.) The marginal cost of producing x liters of orange juice is

C9sxd −0.82 2 0.00003x 1 0.000000003x 2

(measured in dollars per liter). The fixed start-up cost is Cs0d −$18,000. Use the Net Change Theorem to find the cost of producing the first 4000 liters of juice. 2. A company estimates that the marginal revenue (in dollars per unit) realized by selling x units of a product is 48 2 0.0012x. Assuming the estimate is accurate, find the increase in rev­ enue if sales increase from 5000 units to 10,000 units. 3. A mining company estimates that the marginal cost of extrac­ting x tonnes of copper ore from a mine is 0.6 1 0.008x, measured in thousands of dollars per ton. Start-up costs are $100,000. What is the cost of extracting the first 50 tonnes of copper? What about the next 50 tonnes?

12. Market Equilibrium In a purely competitive market, the price of a good is naturally driven to the value where the quantity demanded by consumers matches the quantity made by producers, and the market is said to be in equilibrium. These values are the coordinates of the point of inter­ section of the supply and demand curves. (a) Given the demand curve p −50 2 1 20x and the supply curve p −20 1 1 10x for a good, at what quantity and price is the market for the good in equilibrium? (b) Find the consumer surplus and the producer surplus when the market is in equilibrium. Illustrate by sketching the supply and demand curves and identifying the surpluses as areas.

13–14 Total Surplus The sum of consumer surplus and producer surplus is called the total surplus; it is one measure economists use as an indicator of the economic health of a society. Total surplus is maximized when the market for a good is in equilibrium. 13. (a) The demand function for an electronics company’s car stereos is psxd −228.4 2 18x and the supply func­ tion is pSsxd −27x 1 57.4, where x is measured in thousands. At what quantity is the market for the stereos in equilibrium? (b) Compute the maximum total surplus for the stereos.

14. A camera company estimates that the demand function for its new digital camera is psxd −312e20.14x and the supply function is estimated to be pSsxd −26e0.2x, where x is mea­ sured in thousands. Compute the maximum total surplus.

15. If the amount of capital that a company has at time t is f std, then the derivative, f 9std, is called the net investment flow. Suppose that the net investment flow is st million dollars per year (where t is measured in years). Find the increase in capital (the capital formation) from the fourth year to the eighth year.

16. If revenue flows into a company at a rate of fstd −9000s1 1 2t , where t is measured in years and f std is measured in dollars per year, find the total revenue obtained in the first four years.

17. Future Value of Income If income is continuously collected at a rate of f std dollars per year and will be invested at a constant interest rate r (compounded continuously) for a period of T years, then the future value of the income is given by y T 0 f std ersT2td dt. Compute the future value after 6 years for income received at a rate of f std −8000 e 0.04t dollars per year and invested at 6.2% interest.

18. Present Value of Income The present value of an income stream is the amount that would need to be invested now to match the future value as described in Exercise 17 and is given by y T 0 f std e2rt dt. Find the present value of the income stream in Exercise 17. 4. The demand function for a particular vacation package is psxd −2000 2 46sx . Find the consumer surplus when the sales level for the packages is 400. Illustrate by drawing the demand curve and identifying the consumer surplus as an area. 5. The demand function for a manufacturer’s microwave oven is psxd −870e20.03x, where x is measured in thousands. Cal­ culate the consumer surplus when the sales level for the ovens is 45,000. 6. If a demand curve is modeled by p −6 2 sxy3500d, find the consumer surplus when the selling price is $2.80. 7. A concert-promoting company has been selling an average of 210 T-shirts at performances for $18 each. The company estimates that for each dollar that the price is lowered, an additional 30 shirts will be sold. Find the demand function for the shirts and calculate the consumer surplus if the shirts are sold for $15 each. 8. A company modeled the demand curve for its product (in dollars) by the equation p −800,000e2xy5000 x 1 20,000

Use a graph to estimate the sales level when the selling price is $16. Then find (approximately) the consumer sur­ plus for this sales level. 9–11 Producer Surplus The supply function pSsxd for a commodity gives the relation between the selling price and the number of units that manufacturers will produce at that price. For a higher price, manufacturers will produce more units, so pS is an increasing function of x. Let X be the amount of the commodity currently produced and let P −pSsX d be the current price. Some pro­ducers would be willing to make and sell the commodity for a lower selling price and are therefore receiving more than their minimal price. The excess is called the producer surplus. An argument similar to that for consumer surplus shows that the surplus is given by the integral y X 0 fP 2 pSsxdg dx 9. Calculate the producer surplus for the supply function pSsxd −3 1 0.01x 2 at the sales level X −10. Illustrate by drawing the supply curve and identifying the producer sur­ plus as an area. 10. If a supply curve is modeled by the equation p −125 1 0.002x 2, find the producer surplus when the selling price is $625. 11. A manufacturer estimates that the supply curve for its prod­ uct (in dollars) is p −s30 1 0.01xe0.001x Find (approximately) the producer surplus when the selling price is $30.
