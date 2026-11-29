# 3.8 Exponential Growth and Decay

SECTION 3.8 Exponential Growth and Decay between the distance D to the target and width W of the target. According to Fitts’ law, the index I of difficulty is modeled by I − log 2S 2D WD This law is used for designing products that involve human– computer interactions.

(a) If W is held constant, what is the rate of change of I with respect to D? Does this rate increase or decrease with increasing values of D?

(b) If D is held constant, what is the rate of change of I with respect to W? What does the negative sign in your answer indicate? Does this rate increase or decrease with increasing values of W?

(c) Do your answers to parts (a) and (b) agree with your intuition? 42. Hermann Ebbinghaus (1850 –1909) pioneered the study of memory. A 2011 article in the Journal of Mathematical Psychology presents the mathematical model Rstd −a 1 bs1 1 ctd2 for the Ebbinghaus forgetting curve, where Rstd is the fraction of memory retained t days after learning a task; a, b, and c are experimentally determined constants between 0 and 1;  is a positive constant; and Rs0d −1. The constants depend on the type of task being learned.

(a) What is the rate of change of retention t days after a task is learned?

(b) Do you forget how to perform a task faster soon after learning it or a long time after you have learned it?

(c) What fraction of memory is permanent? 43. The difficulty of “acquiring a target” (such as using a mouse to click on an icon on a computer screen) depends on the ratio Exponential Growth and Decay In many natural phenomena, quantities grow or decay at a rate proportional to their size. For instance, if y −fstd is the number of individuals in a population of animals or bacteria at time t, then it seems reasonable to expect that the rate of growth f9std is proportional to the population fstd; that is, f9std −kfstd for some constant k. Indeed, under ideal conditions (unlimited environment, adequate nutrition, immunity to disease) the mathematical model given by the equation f9std −kfstd predicts what actually happens fairly accurately. Another example occurs in nuclear physics: the mass of a radioactive substance decays at a rate proportional to the mass. In chemistry, the rate of a uni­ molecular first-order reaction is proportional to the concentration of the substance. In finance, the value of a savings account with continuously compounded interest increases at a rate proportional to that value. In general, if ystd is the value of a quantity y at time t and if the rate of change of y with respect to t is proportional to its size ystd at any time, then dy dt −ky where k is a constant. Equation 1 is sometimes called the law of natural growth (if k . 0d or the law of natural decay (if k , 0). It is called a differential equation because it involves an unknown function y and its derivative dyydt. It’s not hard to think of a solution of Equation 1. This equation asks us to find a function whose derivative is a constant multiple of itself. We have met such functions in this chapter. Any exponential function of the form ystd −Ce kt, where C is a constant, satisfies dy dt −Cske ktd −ksCe ktd −ky We will see in Section 9.4 that any function that satisfies dyydt −ky must be of the form y −Ce kt. To see the significance of the constant C, we observe that ys0d −Ce k0 −C 3.8

# CHAPTER 3    Differentiation Rules

Therefore C is the initial value of the function. 2 Theorem The only solutions of the differential equation dyydt −ky are the exponential functions ystd −ys0de kt ■ Population Growth What is the significance of the proportionality constant k ? In the context of population growth, where Pstd is the size of a population at time t, we can write dP dt −kP or dPydt P −k The quantity dPydt P is the growth rate divided by the population size; it is called the relative growth rate. According to (3), instead of saying “the growth rate is proportional to population size” we could say “the relative growth rate is constant.” Then Theorem 2 says that a population with constant relative growth rate must grow exponentially. Notice that the relative growth rate k appears as the coefficient of t in the exponential function Ce kt. For instance, if dP dt −0.02P and t is measured in years, then the relative growth rate is k −0.02 and the population grows at a relative rate of 2% per year. If the population at time 0 is P0 , then the expression for the population is Pstd −P0e 0.02t EXAMPLE 1 Use the fact that the world population was 2560 million in 1950 and 3040 million in 1960 to model the population of the world in the second half of the 20th century. (Assume that the growth rate is proportional to the population size.) What is the relative growth rate? Use the model to estimate the world population in 1993 and to predict the population in the year 2025. SOLUTION We measure the time t in years and let t −0 in the year 1950. We measure the population Pstd in millions of people. Then Ps0d −2560 and Ps10d −3040. Since we are assuming that dPydt −kP, Theorem 2 gives Pstd −Ps0de kt −2560e kt Ps10d −2560e 10k −3040 k −1 10 ln 3040 2560 < 0.017185 The relative growth rate is about 1.7% per year and the model is Pstd −2560e 0.017185t

SECTION 3.8 Exponential Growth and Decay We estimate that the world population in 1993 was Ps43d −2560e 0.017185s43d < 5360 million The model predicts that the population in 2025 will be Ps75d −2560e 0.017185s75d < 9289 million The graph in Figure 1 shows that the model is fairly accurate to the end of the 20th century (the dots represent the actual population), so the estimate for 1993 is quite reliable. But the prediction for 2025 may not be so accurate.

P t Years since 1950 Population (in millions) P=2560e0.017185t  ■ ■ Radioactive Decay Radioactive substances decay by spontaneously emitting radiation. If mstd is the mass remaining from an initial mass m0 of the substance after time t, then the relative decay rate 2dmydt has been found experimentally to be constant. (Since dmydt is negative, the relative decay rate is positive.) It follows that dt −km where k is a negative constant. In other words, radioactive substances decay at a rate proportional to the remaining mass. This means that we can use Theorem 2 to show that the mass decays exponentially: mstd −m0 e kt Physicists express the rate of decay in terms of half-life, the time required for half of any given quantity to decay. EXAMPLE 2 The half-life of radium-226 is 1590 years. (a) A sample of radium-226 has mass 100 mg. Find a formula for the mass of the sample that remains after t years. (b) Find the mass remaining after 1000 years correct to the nearest milligram. (c) When will the mass be reduced to 30 mg? SOLUTION (a) Let mstd be the mass of radium-226 (in milligrams) that remains after t years. Then dmydt −km and ms0d −100, so Theorem 2 gives mstd −ms0de kt −100e kt FIGURE 1 A model for world population growth in the second half of the 20th century

# CHAPTER 3    Differentiation Rules

In order to determine the value of k, we use the fact that ms1590d −1 2s100d. Thus 100e 1590k −50 so e 1590k −1 and 1590k −ln 1 2 −2ln 2 k −2 ln 2 Therefore mstd −100e2sln 2dty1590 We could use the fact that e ln 2 −2 to write the expression for mstd in the alternative form mstd −100 3 22ty1590 (b) The mass remaining after 1000 years is ms1000d −100e2sln 2d1000y1590 < 65 mg (c) We want to find the value of t such that mstd −30, that is, 100e2sln 2dty1590 −30 or e2sln 2dty1590 −0.3 We solve this equation for t by taking the natural logarithm of both sides: 2 ln 2 1590 t −ln 0.3 Thus t −21590 ln 0.3 ln 2 < 2762 years ■ As a check on our work in Example 2, we use a calculator or computer to draw the graph of mstd in Figure 2 together with the horizontal line m −30. These curves intersect when t < 2800, and this agrees with the answer to part (c). ■ Newton’s Law of Cooling Newton’s Law of Cooling states that the rate of cooling of an object is proportional to the temperature difference between the object and its surroundings, provided that this difference is not too large. (This law also applies to warming.) If we let Tstd be the temperature of the object at time t and Ts be the temperature of the surroundings, then we can formulate Newton’s Law of Cooling as a differential equation: dT dt −ksT 2 Tsd where k is a constant. This equation is not quite the same as Equation 1, so we make the change of variable ystd −Tstd 2 Ts . Because Ts is constant, we have y9std −T9std and so the equation becomes dy dt −ky We can then use Theorem 2 to find an expression for y, from which we can find T. EXAMPLE 3 A bottle of iced tea at room temperature (24°C) is placed in a refrigerator where the temperature is 7°C. After half an hour the tea has cooled to 16°C. (a) What is the temperature of the tea after another half hour? (b) How long does it take for the tea to cool to 10°C ? m=30 m=100e_(ln 2)t/1590 FIGURE 2

SECTION 3.8 Exponential Growth and Decay SOLUTION (a) Let Tstd be the temperature of the tea after t minutes. The surrounding temperature is Ts −78C, so Newton’s Law of Cooling states that dT dt −ksT 2 7d If we let y −T 2 7, then ys0d −Ts0d 2 7 −24 2 7 −17, so y satisfies dy dt −ky ys0d −17 and by (2) we have ystd −ys0de kt −17e kt We are given that Ts30d −16, so ys30d −16 2 7 −9 and 17e30k −9 e30k −9 Taking logarithms, we have k −ln( 9 17) < 20.02120 Thus ystd −17e20.02120t Tstd −7 1 17e20.02120t Ts60d −7 1 17e20.02120s60d < 11.8 So after another half hour the tea has cooled to about 11.8°C. (b) We have Tstd −10 when 7 1 17e20.02120t 5 10 e20.02120t 5 3 t 5 ln( 3 17) 20.02120 < 81.8 The tea cools to 10°C after about 1 hour 22 minutes. ■ Notice that in Example 3 we have t l ` Tstd −lim t l ` s7 1 17e20.02120td −7 1 17 0 −7 This means that, as expected, the temperature of the tea approaches the ambient temperature inside the refrigerator. The graph of the temperature function is shown in Figure 3. ■ Continuously Compounded Interest EXAMPLE 4 If $5000 is invested at 2% interest, compounded annually, then after 1 year the investment is worth $5000s1.02d −$5100.00, after 2 years it’s worth [$5000s1.02d]s1.02d −$5202.00, and after t years it’s worth $5000s1.02dt. In general, if an amount A0 is invested at an interest rate r (r −0.02 in this example), then after t years it’s worth A0s1 1 rdt. Usually, interest is compounded more frequently, say, n times per year. Then in each compounding period the rate is ryn, and there are nt compounding periods in t years, so the value of the investment is A −A0S1 1 r nD nt T t (°F) (min) FIGURE 3

# CHAPTER 3    Differentiation Rules

For instance, after 3 years at 2% interest a $5000 investment will be worth $5000s1.02d3 −$5306.04 with annual compounding $5000s1.01d6 −$5307.60 with semiannual compounding $5000s1.005d12 −$5308.39 with quarterly compounding $5000S1 1 0.02 12 D −$5308.92 with monthly compounding $5000S1 1 0.02 365D 365?3 −$5309.17 with daily compounding You can see that the interest paid increases as the number of compounding periods snd increases. If we let n l `, then we will be compounding the interest continuously and the value of the investment will be Astd −lim n l ` A0S1 1 r nD nt −lim n l ` A0FS1 1 r nD nyrG rt −A0Flim n l ` S1 1 r nD nyrG rt −A0F lim ml ` S1 1 1 mG rt (where m −nyr) But the limit in this expression is equal to the number e (see Equation 3.6.6). So with continuous compounding of interest at interest rate r, the amount after t years is Astd −A0e rt If we differentiate this equation, we get dA dt −rA0e rt −rAstd which says that, with continuous compounding of interest, the rate of increase of an investment is proportional to its size. Returning to the example of $5000 invested for 3 years at 2% interest, we see that with continuously compounding of interest the value of the investment will be As3d −$5000es0.02d3 −$5309.18 Notice how close this is to the amount we calculated for daily compounding, $5309.17. But the amount is easier to compute if we use continuous compounding. ■ Equation 3.6.6: e −lim n l ` S1 1 1 nD n

SECTION 3.8 Exponential Growth and Decay 3.8 Exercises 1. A population of the yeast cell Saccharomyces cerevisiae (a yeast used for fermentation) develops with a constant relative growth rate of 0.4159 per hour. The initial population consists of 3.8 million cells. Find the population size after 2 hours. 2. A common inhabitant of human intestines is the bacterium Escherichia coli, named after the German pediatrician Theodor Escherich, who identified it in 1885. A cell of this bacterium in a nutrient-broth medium divides into two cells every 20 minutes. The initial population of a culture is 50 cells.

(a) Find the relative growth rate.

(b) Find an expression for the number of cells after t hours.

(c) Find the number of cells after 6 hours.

(d) Find the rate of growth after 6 hours.

(e) When will the population reach a million cells? 3. A culture of the bacterium Salmonella enteritidis initially contains 50 cells. When introduced into a nutrient broth, the culture grows at a rate proportional to its size. After 1.5 hours the population has increased to 975.

(a) Find an expression for the number of bacteria after t hours.

(b) Find the number of bacteria after 3 hours.

(c) Find the rate of growth after 3 hours.

(d) After how many hours will the population reach 250,000 ? 4. A bacteria culture grows with constant relative growth rate. The bacteria count was 400 after 2 hours and 25,600 after 6 hours.

(a) What is the relative growth rate? Express your answer as a percentage.

(b) What was the initial size of the culture?

(c) Find an expression for the number of bacteria after t hours.

(d) Find the number of bacteria after 4.5 hours.

(e) Find the rate of growth after 4.5 hours.

(f ) When will the population reach 50,000 ? 5. The table gives estimates of the world population, in millions, from 1750 to 2000. Year Population (millions) Year Population (millions)

(a) Use the exponential model and the population figures for 1750 and 1800 to predict the world population in 1900 and 1950. Compare with the actual figures.

(b) Use the exponential model and the population figures for 1850 and 1900 to predict the world population in 1950. Compare with the actual population.

(c) Use the exponential model and the population figures for 1900 and 1950 to predict the world population in 2000. Compare with the actual population and try to explain the discrepancy. 6. The table gives census data for the population of Indonesia, in millions, during the second half of the 20th century. Year Population (millions)

(a) Assuming the population grows at a rate proportional to its size, use the census data for 1950 and 1960 to predict the population in 1980. Compare with the actual figure.

(b) Use the census data for 1960 and 1980 to predict the population in 2000. Compare with the actual population.

(c) Use the census data for 1980 and 2000 to predict the population in 2010 and compare with the actual population of 243 million.

(d) Use the model in part (c) to predict the population in 2025. Do you think the prediction will be too high or too low? Why? 7. Experiments show that if the chemical reaction N2O5 l 2NO2 1 1 2O2 takes place at 458C, the rate of reaction of dinitrogen pentoxide is proportional to its concentration as follows: 2 dfN2O5g dt −0.0005fN2O5g

(a) Find an expression for the concentration fN2O5g after t seconds if the initial concentration is C.

(b) How long will the reaction take to reduce the concentration of N2O5 to 90% of its original value?

# CHAPTER 3    Differentiation Rules

8. Strontium-90 has a half-life of 28 days.

(a) A sample has initial mass 50 mg. Find a formula for the mass remaining after t days.

(b) Find the mass remaining after 40 days.

(c) How long does it take the sample to decay to a mass of 2 mg?

(d) Sketch the graph of the mass function. 9. The half-life of cesium-137 is 30 years. Suppose we have a 100-mg sample.

(a) Find the mass that remains after t years.

(b) How much of the sample remains after 100 years?

(c) After how long will only 1 mg remain? 10. A sample of einsteinium-252 decayed to 64.3% of its original mass after 300 days.

(a) What is the half-life of einsteinium-252?

(b) How long would it take the sample to decay to one-third of its original mass? 11–13 Radiocarbon Dating Scientists can determine the age of ancient objects by the method of radiocarbon dating. The bombardment of the upper atmosphere by cosmic rays converts nitrogen to a radioactive isotope of carbon, 14 C, with a half-life of about 5730 years. Vegetation absorbs carbon dioxide through the atmosphere and animal life assimilates 14 C through food chains. When a plant or animal dies, it stops replacing its carbon and the amount of 14 C present begins to decrease through radioactive decay. Therefore the level of radioactivity must also decay exponentially. 11. A discovery revealed a parchment fragment that had about 74% as much 14 C radioactivity as does plant material on the earth today. Estimate the age of the parchment. 12. Dinosaur fossils are too old to be reliably dated using carbon-14. Suppose we had a 68-million-year-old dinosaur fossil. What fraction of the living dinosaur’s 14 C would be remaining today? Suppose the minimum detectable mass is 0.1%. What is the maximum age of a fossil that could be dated using 14 C? 13. Dinosaur fossils are often dated by using an element other than carbon, such as potassium-40, that has a longer half-life (in this case, approximately 1.25 billion years). Suppose the minimum detectable mass is 0.1% and a dinosaur is dated with 40K to be 68 million years old. Is such a dating possible? In other words, what is the maximum age of a fossil that could be dated using 40K? 14. A curve passes through the point s0, 5d and has the property that the slope of the curve at every point P is twice the y-coordinate of P. What is the equation of the curve? 15. A roast turkey is removed from an oven when its temperature has reached 85°C and is placed on a table in a room where the ambient temperature is 22°C.

(a) If the temperature of the turkey is 658C after half an hour, what is the temperature after 45 minutes?

(b) When will the turkey have cooled to 408C ? 16. In a murder investigation, the temperature of the corpse was 32.5°C at 1:30 pm and 30.3°C an hour later. Normal body temperature is 37.0°C and the ambient temperature was 20.0°C. When did the murder take place? 17. When a cold drink is taken from a refrigerator, its temperature is 5°C. After 25 minutes in a 20°C room its temperature has increased to 10°C.

(a) What is the temperature of the drink after 50 minutes?

(b) When will its temperature reach 15°C? 18. A freshly brewed cup of coffee has temperature 958C in a 20°C room. When its temperature is 70°C, it is cooling at a rate of 1°C per minute. When does this occur? 19. The rate of change of atmospheric pressure P with respect to altitude h is proportional to P, provided that the temperature is constant. At 15°C the pressure is 101.3 kPa at sea level and 87.14 kPa at h −1000 m.

(a) What is the pressure at an altitude of 3000 m?

(b) What is the pressure at the top of Mount McKinley, at an altitude of 6187 m? 20. (a) If $2500 is borrowed at 4.5% interest, find the amounts due at the end of 3 years if the interest is compounded (i) annually, (ii) quarterly, (iii) monthly, (iv) weekly, (v) daily, (vi) hourly, and (vii) continuously.

(b) Suppose $2500 is borrowed and the interest is com­pounded continuously. If Astd is the amount due after t years, where 0 < t < 3, graph Astd for each of the interest rates 5%, 6%, and 7% on a common screen. 21. (a) If $4000 is invested at 1.75% interest, find the value of the investment at the end of 5 years if the interest is com­ pounded (i) annually, (ii) semiannually, (iii) monthly, (iv) weekly, (v) daily, and (vi) continuously.

(b) If Astd is the amount of the investment at time t for the case of continuous compounding, write a differential equation and an initial condition satisfied by Astd. 22. (a) How long will it take an investment to double in value if the interest rate is 3%, compounded continuously?

(b) What is the equivalent annual interest rate? ;
