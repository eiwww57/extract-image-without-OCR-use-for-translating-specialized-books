# 1.4 Exponential Functions

SECTION 1.4 Exponential Functions

(c) Sketch the graph of the voltage Vstd in a circuit if the switch is turned on at time t −7 seconds and the voltage is gradually increased to 100 volts over a period of 25 seconds. Write a formula for Vstd in terms of Hstd for t < 32. 65. Let f and t be linear functions with equations f sxd −m1x 1 b1 and tsxd −m2x 1 b2. Is f 8 t also a linear function? If so, what is the slope of its graph? 66. If you invest x dollars at 4% interest compounded annually, then the amount Asxd of the investment after one year is Asxd −1.04x. Find A 8 A, A 8 A 8 A, and A 8 A 8 A 8 A. What do these compositions represent? Find a formula for the composition of n copies of A. 67. (a) If tsxd −2x 1 1 and hsxd −4x 2 1 4x 1 7, find a function f such that f 8 t −h. (Think about what operations you would have to perform on the formula for t to end up with the formula for h.)

(b) If f sxd −3x 1 5 and hsxd −3x 2 1 3x 1 2, find a function t such that f 8 t −h. 68. If f sxd −x 1 4 and hsxd −4x 2 1, find a function t such that t 8 f −h. 69. Suppose t is an even function and let h −f 8 t. Is h always an even function? 70. Suppose t is an odd function and let h −f 8 t. Is h always an odd function? What if f is odd? What if f is even? 71. Let f sxd be a function with domain R .

(a) Show that Esxd −f sxd 1 f s2xd is an even function.

(b) Show that Osxd −f sxd 2 f s2xd is an odd function.

(c) Prove that every function f sxd can be written as a sum of an even function and an odd function.

(d) Express the function f sxd −2 x 1 sx 2 3d2 as a sum of an even function and an odd function. 62. An airplane is flying at a speed of 560 kmyh at an altitude of two kilometers and passes directly over a radar station at time t −0.

(a) Express the horizontal distance d (in kilometers) that the plane has flown as a function of t.

(b) Express the distance s between the plane and the radar station as a function of d.

(c) Use composition to express s as a function of t. 63. The Heaviside Function The Heaviside function H is defined by Hstd −H if t , 0 if t > 0 It is used in the study of electric circuits to represent the sudden surge of electric current, or voltage, when a switch is instantaneously turned on.

(a) Sketch the graph of the Heaviside function.

(b) Sketch the graph of the voltage Vstd in a circuit if the switch is turned on at time t −0 and 120 volts are applied instantaneously to the circuit. Write a formula for Vstd in terms of Hstd.

(c) Sketch the graph of the voltage Vstd in a circuit if the switch is turned on at time t −5 seconds and 240 volts are applied instantaneously to the circuit. Write a formula for Vstd in terms of Hstd. (Note that starting at t −5 corre­sponds to a translation.) 64. The Ramp Function The Heaviside function defined in Exercise 63 can also be used to define the ramp function y −ctHstd, which represents a gradual increase in voltage or current in a circuit.

(a) Sketch the graph of the ramp function y −tHstd.

(b) Sketch the graph of the voltage Vstd in a circuit if the switch is turned on at time t −0 and the voltage is gradually increased to 120 volts over a 60-second time interval. Write a formula for Vstd in terms of Hstd for t < 60. Exponential Functions The function fsxd −2x is called an exponential function because the variable, x, is the exponent. It should not be confused with the power function tsxd −x 2, in which the variable is the base. ■ Exponential Functions and Their Graphs In general, an exponential function is a function of the form fsxd −b x where b is a positive constant. Let’s recall what this means. If x −n, a positive integer, then b n −b ? b ? ∙∙∙? b

n factors 1.4 In Appendix G we present an alternative approach to the exponential and logarithmic functions using integral calculus.

# CHAPTER 1    Functions and Models

If x −0, then b 0 −1, and if x −2n, where n is a positive integer, then b 2n −1 b n If x is a rational number, x −pyq, where p and q are integers and q . 0, then b x −b pyq −s q b p −(s q b ) p But what is the meaning of b x if x is an irrational number? For instance, what is meant by 2s3 or 5 ? To help us answer this question we first look at the graph of the function y −2x, where x is rational. A representation of this graph is shown in Figure 1. We want to enlarge the domain of y −2x to include both rational and irrational numbers. There are holes in the graph in Figure 1 corresponding to irrational values of x. We want to fill in the holes by defining fsxd −2x, where x [ R, so that f is an increasing function. In particular, since the irrational number s3 satisfies 1.7 , s3 , 1.8 we must have 21.7 , 2s3 , 21.8 and we know what 21.7 and 21.8 mean because 1.7 and 1.8 are rational numbers. Similarly, if we use better approximations for s3 , we obtain better approximations for 2s3: 1.73 , s3 , 1.74 ? 21.73 , 2s3 , 21.74 1.732 , s3 , 1.733 ? 21.732 , 2s3 , 21.733 1.7320 , s3 , 1.7321 ? 21.7320 , 2s3 , 21.7321 1.73205 , s3 , 1.73206 ? 21.73205 , 2s3 , 21.73206 . .

. . . .

. . . .

. . It can be shown that there is exactly one number that is greater than all of the numbers 21.7, 21.73, 21.732, 21.7320, 21.73205, . . . and less than all of the numbers 21.8, 21.74, 21.733, 21.7321, 21.73206, . . . We define 2s3 to be this number. Using the preceding approximation process we can compute it correct to six decimal places: 2s3 < 3.321997 Similarly, we can define 2x (or b x, if b . 0) where x is any irrational number. Figure 2 shows how all the holes in Figure 1 have been filled to complete the graph of the function fsxd −2x, x [ R. y FIGURE 1 Representation of y −2x, x rational y A proof of this fact is given in J. Marsden and A. Weinstein, Calculus Unlimited (Menlo Park, CA: Benjamin/ Cummings, 1981). FIGURE 2 y −2 x, x real

SECTION 1.4 Exponential Functions The graphs of members of the family of functions y −b x are shown in Figure 3 for various values of the base b. Notice that all of these graphs pass through the same point s0, 1d because b 0 −1 for b ± 0. Notice also that as the base b gets larger, the exponential function grows more rapidly (for x . 0). 1® 1.5® 2® 4 ® 10® ” ’® ” ’® y You can see from Figure 3 that there are basically three kinds of exponential functions y −b x. If 0 , b , 1, the exponential function decreases; if b −1, it is a constant; and if b . 1, it increases. These three cases are illustrated in Figure 4. Observe that if b ± 1, then the exponential function y −b x has domain R and range s0, `d. Notice also that, since s1ybdx −1yb x −b 2x, the graph of y −s1ybdx is just the reflection of the graph of y −b x about the y-axis. (a) y=b®, 0<b<1 (b) y=1® (c) y=b®, b>1 (0, 1) (0, 1) y y y One reason for the importance of the exponential function lies in the following properties. If x and y are rational numbers, then these laws are well known from elementary algebra. It can be proved that they remain true for arbitrary real numbers x and y. Laws of Exponents If a and b are positive numbers and x and y are any real numbers, then 1. b x1y −b xb y 2. b x2y −b x b y 3. sb xdy −b xy 4. sabdx −a xb x EXAMPLE 1 Sketch the graph of the function y −3 2 2x and determine its domain and range. SOLUTION First we reflect the graph of y −2x [shown in Figures 2 and 5(a)] about the x-axis to get the graph of y −22x in Figure 5(b). Then we shift the graph of y −22x FIGURE 3 If 0 , b , 1, then b x approaches 0 as x becomes large. If b . 1, then b x approaches 0 as x decreases through negative values. In both cases the x-axis is a horizontal asymptote. These matters are discussed in Sec­tion 2.6. FIGURE 4 www.StewartCalculus.com For review and practice using the Laws of Exponents, click on Review of Algebra. For a review of reflecting and shifting graphs, see Section 1.3.

# CHAPTER 1    Functions and Models

upward 3 units to obtain the graph of y −3 2 2x in Figure 5(c). The domain is R and the range is s2`, 3d. (a) y=2® y _1 (b) y=_2® y y=3 (c) y=3-2® y ■ EXAMPLE 2 Use a graphing calculator or computer to compare the exponential function fsxd −2x and the power function tsxd −x 2. Which function grows more quickly when x is large? SOLUTION Figure 6 shows both functions graphed in the viewing rectangle f22, 6g by f0, 40g. We see that the graphs intersect three times, but for x . 4 the graph of fsxd −2x stays above the graph of tsxd −x 2. Figure 7 gives a more global view and shows that for large values of x, the exponential function fsxd −2x grows far more rapidly than the power function tsxd −x 2. y=2® y=≈ _2 y=2® y=≈ FIGURE 6 FIGURE 7 ■ ■ Applications of Exponential Functions The exponential function occurs very frequently in mathematical models of nature and society. Here we indicate briefly how it arises in the description of increasing population or decreasing viral loads. In later chapters we will pursue these and other applications in greater detail. First we consider a population of bacteria in a homogeneous nutrient medium. Suppose that by sampling the population at certain intervals, it is determined that the population doubles every hour. If the number of bacteria at time t is pstd, where t is measured in hours, and the initial population is ps0d −1000, then we have ps1d −2ps0d −2 3 1000 ps2d −2ps1d −22 3 1000 ps3d −2ps2d −23 3 1000 FIGURE 5 Example 2 shows that y −2x increases more quickly than y −x 2. To demonstrate just how quickly f sxd −2x increases, let’s perform the following thought experiment. Suppose we start with a piece of paper 25 micrometers thick and we fold it in half 50 times. Each time we fold the paper in half, the thickness of the paper doubles, so the thickness of the resulting paper would be 250y2500 centimeters. How thick do you think that is? It works out to be more than 17 million miles!

SECTION 1.4 Exponential Functions It seems from this pattern that, in general, pstd −2t 3 1000 −s1000d2t This population function is a constant multiple of the exponential function y −2t, so it exhibits the rapid growth that we observed in Figure 7. Under ideal conditions (unlimited space and nutrition and absence of disease) this exponential growth is typical of what actually occurs in nature. EXAMPLE 3 Table 1 shows data for the population of the world in the 20th century and Figure 8 shows the corresponding scatter plot. The pattern of the data points in Figure 8 suggests exponential growth, so we use a graphing calculator (or computer) with exponential regression capability to apply the method of least squares and obtain the exponential model Pstd −s1.43653 3 109d s1.01395dt where t −0 corresponds to 1900. Figure 9 shows the graph of this exponential function together with the original data points. We see that the exponential curve fits the data reasonably well. The period of relatively slow population growth is explained by the two world wars and the Great Depression of the 1930s. 5x10' P t Years since 1900 5x10' P t Years since 1900 FIGURE 8 Scatter plot for world population growth FIGURE 9 Exponential model for world population growth ■ EXAMPLE 4 In 1995 a research article was published that detailed the effect of the protease inhibitor ABT-538 on the human immunodeficiency virus HIV-1.1 Table 2 shows values of the plasma viral load Vstd of patient 303, measured in RNA copies per mL, t days after ABT-538 treatment was begun. The corresponding scatter plot is shown in Figure 10 (on the following page). The rather dramatic decline of the viral load that we see in Figure 10 reminds us of the graphs of the exponential function y −b x in Figures 3 and 4(a) for the case where the base b is less than 1. So let’s model the function Vstd by an exponential function. Using a graphing calculator or computer to fit the data in Table 2 with an exponential Table 2 t (days) Vstd 76.0 53.0 18.0 9.4 5.2 3.6 Table 1 World Population t (years since 1900) Population P (millions) 1. D. Ho et al., “Rapid Turnover of Plasma Virions and CD4 Lymphocytes in HIV-1 Infection,” Nature 373 (1995): 123–26.

# CHAPTER 1    Functions and Models

function of the form y −a ? bt, we obtain the model V −96.39785 ? s0.818656dt In Figure 11 we graph this exponential function with the data points and observe that the model represents the viral load reasonably well for the first month of treatment. RNA copies / mL t (days) FIGURE 10 Plasma viral load in patient 303 RNA copies / mL t (days) FIGURE 11 Exponential model for viral load ■ In Example 3 we used an exponential function of the form y −a b t, b . 1, to model an increasing population and in Example 4 we used y −a b t, b , 1, to model a decreasing viral load. In Section 3.8 we will explore additional examples of quantities that grow or decline exponentially, including the value of an investment account with compounding interest and the amount of radioactive material that remains as the material decays. ■The Number e Of all possible bases for an exponential function, there is one that is most convenient for the purposes of calculus. The choice of a base b is influenced by the way the graph of y −b x crosses the y-axis. Figures 12 and 13 show the tangent lines to the graphs of y −2x and y −3x at the point s0, 1d. (Tangent lines will be defined precisely in Section 2.7. For present purposes, you can think of the tangent line to an exponential graph at a point as the line that touches the graph only at that point.) If we measure the slopes of these tangent lines at s0, 1d, we find that m < 0.7 for y −2x and m < 1.1 for y −3x. It turns out, as we will see in Chapter 3, that some of the formulas of calculus will be greatly simplified if we choose the base b so that the slope of the tangent line to y −b x at s0, 1d is exactly 1. (See Figure 14.) In fact, there is such a number and it is denoted by the letter e. (This notation was chosen by the Swiss mathematician Leonhard Euler in 1727, probably because it is the first letter of the word exponential.) In view of mÅ1.1 y=2® mÅ0.7 y y=3® y FIGURE 12 FIGURE 13 y=´ m=1 y FIGURE 14

SECTION 1.4 Exponential Functions Figures 12 and 13, it comes as no surprise that the number e lies between 2 and 3 and the graph of y −e x lies between the graphs of y −2x and y −3x. (See Figure 15.) In Chapter 3 we will see that the value of e, correct to five decimal places, is e < 2.71828 We call the function fsxd −e x the natural exponential function. y=2® y=e® y=3® y EXAMPLE 5 Graph the function y −1 2e2x 2 1 and state the domain and range. SOLUTION We start with the graph of y −e x from Figures 14 and 16(a) and reflect about the y-axis to get the graph of y −e2x in Figure 16(b). (Notice that the tangent line to the graph at the y-intercept has slope 21.) Then we compress the graph vertically by a factor of 2 to obtain the graph of y −1 2e2x in Figure 16(c). Finally, we shift the graph downward one unit to get the desired graph in Figure 16(d). The domain is R and the range is s21, `d. (d) y= e–®-1 y=_1 (c) y= e–® (b) y=e–® y (a) y=´ y y y FIGURE 16 ■ How far to the right do you think we would have to go for the height of the graph of y −e x to exceed a million? The next example demonstrates the rapid growth of this function by providing an answer that might surprise you. EXAMPLE 6 Use a graphing calculator or computer to find the values of x for which e x . 1,000,000. SOLUTION In Figure 17 we graph both the function y −e x and the horizontal line y −1,000,000. We see that these curves intersect when x < 13.8. So e x . 106 when x . 13.8. It is perhaps surprising that the values of the exponential function have already surpassed a million when x is only 14.  ■ FIGURE 15 The graph of y −e x lies between the graphs of y −2x and y −3x. 1.5x10^ y=´ y=10^ FIGURE 17

# CHAPTER 1    Functions and Models

1.4 Exercises 16. Starting with the graph of y −e x, find the equation of the graph that results from

(a) reflecting about the line y −4.

(b) reflecting about the line x −2. 17–18 Find the domain of each function. 17. (a) f sxd −1 2 e x 2 1 2 e12x 2 (b) f sxd −1 1 x e cos x 18. (a) tstd −s10 t 2 100 (b) tstd −sinse t 2 1d 19–20 Find the exponential function f sxd −Cb x whose graph is given. 19. 20. (1, 6) (3, 24) y (_1, 3) ”1, ’ y 21. If f sxd −5x, show that fsx 1 hd 2 fsxd h −5xS 5h 2 1 h D 22. Suppose you are offered a job that lasts one month. Which of the following methods of payment do you prefer?

I. One million dollars at the end of the month.

II. One cent on the first day of the month, two cents on the second day, four cents on the third day, and, in general, 2n21 cents on the nth day. 23. Suppose the graphs of f sxd −x 2 and tsxd −2x are drawn on a coordinate grid where the unit of measurement is 3 centimeters. Show that at a distance 1 m to the right of the origin, the height of the graph of f is 15 m but the height of the graph of t is about 419 km. 24. Compare the functions f sxd −x 5 and tsxd −5x by graphing both functions in several viewing rectangles. Find all points of intersection of the graphs correct to one decimal place. Which function grows more rapidly when x is large? 25. Compare the functions f sxd −x 10 and tsxd −e x by graphing both functions in several viewing rectangles. When does the graph of t finally surpass the graph of f ? 26. Use a graph to estimate the values of x such that e x . 1,000,000,000. ; ; ; 1–2 Use the Laws of Exponents to rewrite and simplify each expression. 1. (a) 226 (b) s23d6

(c) s 4 x 5

(d) x 3 x n x n11 (e) b3s3b21d22 (f ) 2x 2y s3x22yd2 2. (a) s 3 4 s 3 108

(b) 272y3 (c) 2x 2s3x 5d2

(d) s2x22d23x23 (e) 3a 3y2 a1y2 a21

(f ) sasb s 3 ab 3. (a) Write an equation that defines the exponential function with base b . 0.

(b) What is the domain of this function?

(c) If b ± 1, what is the range of this function?

(d) Sketch the general shape of the graph of the exponential function for each of the following cases. (i) b . 1 (ii) b −1 (iii) 0 , b , 1 4. (a) How is the number e defined?

(b) What is an approximate value for e ?

(c) What is the natural exponential function? 5–8 Graph the given functions on a common screen. How are these graphs related? 5. y −2x, y −e x, y −5x, y −20 x 6. y −e x, y −e 2x, y −8x, y −82x 7. y −3x, y −10 x, y −( 1 3) x, y −( 1 10) 8. y −0.9 x, y −0.6x, y −0.3x, y −0.1x 9–14 Make a rough sketch by hand of the graph of the function. Use the graphs given in Figures 3 and 15 and, if necessary, the transformations of Section 1.3. 9. tsxd −3x 1 1 10. hsxd −2( 1 2) x 2 3 11. y −2e2x 12. y −4 x12 13. y −1 2 1 2e2x 14. y −e| x| 15. Starting with the graph of y −e x, write the equation of the graph that results from

(a) shifting 2 units downward.

(b) shifting 2 units to the right.

(c) reflecting about the x-axis.

(d) reflecting about the y-axis.

(e) reflecting about the x-axis and then about the y-axis. ;

SECTION 1.4 Exponential Functions 29. A bacteria culture starts with 500 bacteria and doubles in size every half hour.

(a) How many bacteria are there after 3 hours?

(b) How many bacteria are there after t hours?

(c) How many bacteria are there after 40 minutes?

(d) Graph the population function and estimate the time for the population to reach 100,000. 30. A gray squirrel population was introduced in a certain region 18 years ago. Biologists observe that the population doubles every six years, and now the population is 600.

(a) What was the initial squirrel population?

(b) What is the expected squirrel population t years after introduction?

(c) Estimate the expected squirrel population 10 years from now. 31. In Example 4, the patient’s viral load V was 76.0 RNA copies per mL after one day of treatment. Use the graph of V in Figure 11 to estimate the additional time required for the viral load to decrease to half that amount. 32. After alcohol is fully absorbed into the body, it is metabolized. Suppose that after consuming several alcoholic drinks earlier in the evening, your blood alcohol concentration (BAC) at midnight is 0.14 gydL. After 1.5 hours your BAC is half this amount.

(a) Find an exponential model for your BAC t hours after midnight.

(b) Graph your BAC and use the graph to determine when your BAC reaches the legal limit of 0.08 gydL. Source: Adapted from P. Wilkinson et al., “Pharmacokinetics of Ethanol after Oral Administration in the Fasting State,” Journal of Pharmacokinetics and Biopharmaceutics 5 (1977): 207–24. 33. If you graph the function f sxd −1 2 e 1yx 1 1 e 1yx you’ll see that f appears to be an odd function. Prove it. 34. Graph several members of the family of functions f sxd − 1 1 ae bx where a . 0. How does the graph change when b changes? How does it change when a changes? 35. Graph several members of the family of functions f sxd −a (e xya 1 e2xya) where a . 0. How does the graph change as a increases? ; ; ; ; ; 27. A researcher is trying to determine the doubling time for a population of the bacterium Giardia lamblia. He starts a culture in a nutrient solution and estimates the bacteria count every four hours. His data are shown in the table. Time (hours) Bacteria count sCFUymLd

(a) Make a scatter plot of the data.

(b) Use a calculator or computer to find an exponential curve f std −a ? bt that models the bacteria population t hours later.

(c) Graph the model from part (b) together with the scatter plot in part (a). Use the graph to estimate how long it takes for the bacteria count to double. Sebastian Kaulitzki / Shutterstock.com G. lamblia 28. The table gives the population of the United States, in millions, for the years 1900 –2010. Use a graphing calculator (or computer) with exponential regression capability to model the US population since 1900. Use the model to estimate the population in 1925 and to predict the popu­ lation in the year 2020. Year Population
