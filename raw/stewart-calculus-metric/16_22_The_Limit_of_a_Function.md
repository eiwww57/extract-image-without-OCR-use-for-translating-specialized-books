# 2.2 The Limit of a Function

SECTION 2.2 The Limit of a Function The Limit of a Function Having seen in the preceding section how limits arise when we want to find the tangent to a curve or the velocity of an object, we now turn our attention to limits in general and numerical and graphical methods for computing them. ■ Finding Limits Numerically and Graphically Let’s investigate the behavior of the function f defined by fsxd −sx 2 1dysx 2 2 1d for values of x near 1. The following table gives values of fsxd for values of x close to 1 but not equal to 1. 0.5 x , 1 f sxd x . 1 f sxd 0.400000 1.5 0.666667 0.5 0.476190 1.1 0.526316 0.9 0.497512 1.01 0.502513 0.99 0.499750 1.001 0.500250 0.999 0.499975 1.0001 0.500025 0.9999 0.5 From the table and the graph of f shown in Figure 1 we see that the closer x is to 1 (on either side of 1), the closer fsxd is to 0.5. In fact, it appears that we can make the values of fsxd as close as we like to 0.5 by taking x sufficiently close to 1. We express this by saying “the limit of the function fsxd −sx 2 1dysx 2 2 1d as x approaches 1 is equal to 0.5.” The notation for this is x l 1 x 2 1 x 2 2 1 −0.5 In general, we use the following notation.

x l a fsxd −L and say “the limit of fsxd, as x approaches a, equals L” if we can make the values of fsxd arbitrarily close to L (as close to L as we like) by restricting x to be sufficiently close to a (on either side of a) but not equal to a. Roughly speaking, this says that the values of fsxd approach L as x approaches a. In other words, the values of fsxd tend to get closer and closer to the number L as x gets closer and closer to the number a (from either side of a) but x ± a. (A more precise definition will be given in Section 2.4.) 2.2 FIGURE 1 ƒ approaches 0.5 as x approaches 1 0.5 x-1 ≈-1 y= y Intuitive Definition of a Limit Suppose fsxd is defined when x is near the number a. (This means that f is defined on some open interval that contains a, except possibly at a itself.) Then we write

# CHAPTER 2    Limits and Derivatives

An alternative notation for x l a fsxd −L is fsxd l L as x l a which is usually read “fsxd approaches L as x approaches a.” Notice the phrase “but x not equal to a” in the definition of limit. This means that in find­ing the limit of fsxd as x approaches a, we never consider x −a. In fact, fsxd need not even be defined when x −a. The only thing that matters is how f is defined near a. Figure 2 shows the graphs of three functions. Note that in part (b), fsad is not defined and in part (c), fsad ± L. But in each case, regardless of what happens at a, it is true that lim x l a fsxd −L. FIGURE 2 lim x l a f sxd −L in all three cases (c) y a (b) y a (a) y a EXAMPLE 1 Estimate the value of lim t l 0 st 2 1 9 2 3 t 2 . SOLUTION The table lists values of the function for several values of t near 0. t st 2 1 9 2 3 t 2 61.0 0.162277 . . . 60.5 0.165525 . . . 60.1 0.166620 . . . 60.05 0.166655 . . . 60.01 0.166666 . . . As t approaches 0, the values of the function seem to approach 0.1666666 . . . and so we guess that

t l 0 st 2 1 9 2 3 t 2 −1 6 ■ In Example 1 what would have happened if we had taken even smaller values of t? The table in the margin shows the results from one calculator; you can see that something strange seems to be happening. If you try these calculations on your own calculator you might get different values, but eventually you will get the value 0 if you make t sufficiently small. Does this t st 2 1 9 2 3 t 2 60.001 0.166667 60.0001 0.166670 60.00001 0.167000 60.000001 0.000000

SECTION 2.2 The Limit of a Function mean that the answer is really 0 instead of 1 6 ? No, the value of the limit is 1 6, as we will show in the next section. The problem is that the calculator gave false values because st 2 1 9 is very close to 3 when t is small. (In fact, when t is sufficiently small, a calculator’s value for st 2 1 9 is 3.000 . . . to as many digits as the calculator is capable of carrying.) Something similar happens when we try to graph the function fstd −st 2 1 9 2 3 t 2 of Example 1 on a graphing calculator or computer. Parts (a) and (b) of Figure 3 show quite accurate graphs of f , and if we trace along the curve, we can estimate easily that the limit is about 1 6. But if we zoom in too much, as in parts (c) and (d), then we get inaccurate graphs, again due to rounding errors within the calculations. 0.1 0.2 0.1 0.2 (a) _5¯t¯5 (b) _0.1¯t¯0.1 (c) _10_6¯t¯10_6 (d) _10_7¯t¯10_7 FIGURE 3 EXAMPLE 2 Guess the value of lim x l 0 sin x . SOLUTION The function fsxd −ssin xdyx is not defined when x −0. Using a calculator (and remembering that, if x [ R, sin x means the sine of the angle whose radian measure is x), we construct a table of values correct to eight decimal places. From the table at the left and the graph in Figure 4 we guess that x l 0 sin x −1 This guess is in fact correct, as will be proved in Chapter 3 using a geometric argument. FIGURE 4 _1 y sin x y=

 ■ www.StewartCalculus.com For a further explanation of why calculators sometimes give false values, click on Lies My Calculator and Computer Told Me. In particular, see the section called The Perils of Subtraction. sin x 61.0 0.84147098 60.5 0.95885108 60.4 0.97354586 60.3 0.98506736 60.2 0.99334665 60.1 0.99833417 60.05 0.99958339 60.01 0.99998333 60.005 0.99999583 60.001 0.99999983

# CHAPTER 2    Limits and Derivatives

EXAMPLE 3 Find lim x l 0 Sx 3 1 cos 5x 10,000D. SOLUTION As before, we construct a table of values. From the first table it appears that the limit might be zero. x 3 1 cos 5x 10,000 1.000028 0.124920 0.5 0.001088 0.1 0.000222 0.05 0.000101 0.01 x 3 1 cos 5x 10,000 0.00010009 0.005 0.00010000 0.001 But if we persevere with smaller values of x, the second table suggests that the limit is more likely to be 0.0001. In Section 2.5 we will be able to show that lim x l 0 cos 5x −1 and that it follows that

x l 0 Sx 3 1 cos 5x 10,000D − 10,000 −0.0001 ■ ■ One-Sided Limits The Heaviside function H is defined by Hstd −H if t , 0 if t > 0 (This function is named after the electrical engineer Oliver Heaviside [1850 –1925] and can be used to describe an electric current that is switched on at time t −0.) Its graph is shown in Figure 5. There is no single number that Hstd approaches as t approaches 0, so lim t l 0 Hstd does not exist. However, as t approaches 0 from the left, Hstd approaches 0. As t approaches 0 from the right, Hstd approaches 1. We indicate this situation symbolically by writing t l 02 Hstd −0 and lim t l 01 Hstd −1 and we call these one-sided limits. The notation t l 02 indicates that we consider only values of t that are less than 0. Likewise, t l 01 indicates that we consider only values of t that are greater than 0.

x la2 fsxd −L and say that the left-hand limit of fsxd as x approaches a [or the limit of fsxd as x approaches a from the left] is equal to L if we can make the values of fsxd arbitrarily close to L by restricting x to be sufficiently close to a with x less than a. We write x l a1 fsxd −L and say that the right-hand limit of fsxd as x approaches a [or the limit of fsxd as x approaches a from the right] is equal to L if we can make the values of fsxd arbitrarily close to L by restricting x to be sufficiently close to a with x greater than a. t y FIGURE 5 The Heaviside function Intuitive Definition of One-Sided Limits We write

SECTION 2.2 The Limit of a Function For instance, the notation x l 52 means that we consider only x , 5, and x l 51 means that we consider only x . 5. Definition 2 is illustrated in Figure 6. y a y ƒ ƒ x a+ x a_ (a) lim ƒ=L (b) lim ƒ=L a Notice that Definition 2 differs from Definition 1 only in that we require x to be less than (or greater than) a. By comparing these definitions, we see that the following is true. 3 lim x l a fsxd −L if and only if lim x l a2 fsxd −L and lim x l a1 fsxd −L EXAMPLE 4 The graph of a function t is shown in Figure 7. y y=© Use the graph to state the values (if they exist) of the following: (a) lim x l 22 tsxd (b) lim x l 21 tsxd (c) lim x l 2 tsxd (d) lim x l 52 tsxd (e) lim x l 51 tsxd (f ) lim x l 5 tsxd SOLUTION Looking at the graph we see that the values of tsxd approach 3 as x approaches 2 from the left, but they approach 1 as x approaches 2 from the right. Therefore (a) lim x l 22 tsxd −3 and (b) lim x l 21 tsxd −1 (c) Since the left and right limits are different, we conclude from (3) that lim x l 2 tsxd does not exist. The graph also shows that (d) lim x l 52 tsxd −2 and (e) lim x l 51 tsxd −2 (f ) This time the left and right limits are the same and so, by (3), we have x l 5 tsxd −2 Despite this fact, notice that ts5d ± 2. ■ FIGURE 6 FIGURE 7

# CHAPTER 2    Limits and Derivatives

■ How Can a Limit Fail to Exist? We have seen that a limit fails to exist at a number a if the left- and right-hand limits are not equal (as in Example 4). The next two examples illustrate additional ways that a limit can fail to exist. EXAMPLE 5 Investigate lim x l 0 sin x . SOLUTION Notice that the function fsxd −sinsyxd is undefined at 0. Evaluating the function for some small values of x, we get fs1d −sin −0

f (1 2) −sin 2 −0 f (1 3) −sin 3 −0 f (1 4) −sin 4 −0 fs0.1d −sin 10 −0 fs0.01d −sin 100 −0 Similarly, fs0.001d −fs0.0001d −0. On the basis of this information we might be tempted to guess that the limit is 0, but this time our guess is wrong. Note that although fs1ynd −sin n −0 for any integer n, it is also true that fsxd −1 for infinitely many values of x (such as 2y5 or 2y101) that approach 0. You can see this from the graph of f shown in Figure 8. y=sin(π/x) y _1 _1 The dashed lines near the y-axis indicate that the values of sinsyxd oscillate between 1 and 21 infinitely often as x approaches 0. Since the values of fsxd do not approach a fixed number as x approaches 0,

x l 0 sin x does not exist ■ Examples 3 and 5 illustrate some of the pitfalls in guessing the value of a limit. It is easy to guess the wrong value if we use inappropriate values of x, but it is difficult to know when to stop calculating values. And, as the discussion after Example 1 shows, sometimes calculators and computers give the wrong values. In the next section, however, we will develop foolproof methods for calculating limits. Another way a limit at a number a can fail to exist is when the function values grow arbitrarily large (in absolute value) as x approaches a. Limits and Technology Some software applications, including computer algebra systems (CAS), can compute limits. In order to avoid the types of pitfalls demonstrated in Examples 1, 3, and 5, such applications don’t find limits by numerical experimentation. Instead, they use more sophisticated techniques such as computing infinite series. You are encouraged to use one of these resources to compute the limits in the examples of this section and check your answers to the exercises in this chapter. FIGURE 8

SECTION 2.2 The Limit of a Function EXAMPLE 6 Find lim x l 0 1 x 2 if it exists. SOLUTION As x becomes close to 0, x 2 also becomes close to 0, and 1yx 2 becomes very large. (See the following table.) In fact, it appears from the graph of the function fsxd −1yx 2 shown in Figure 9 that the values of fsxd can be made arbitrarily large by taking x close enough to 0. Thus the values of fsxd do not approach a number, so lim x l 0 s1yx 2d does not exist.

x 2 60.5 60.2 60.1 60.05 60.01 10,000 60.001 1,000,000 y= y ≈ FIGURE 9  ■ ■ Infinite Limits; Vertical Asymptotes To indicate the kind of behavior exhibited in Example 6, we use the notation x l 0 1 x 2 −` This does not mean that we are regarding ` as a number. Nor does it mean that the limit exists. It simply expresses the particular way in which the limit does not exist: 1yx 2 can be made as large as we like by taking x close enough to 0. In general, we write symbolically x l a fsxd −` to indicate that the values of fsxd tend to become larger and larger (or “increase without bound”) as x becomes closer and closer to a.

x l a fsxd −` means that the values of fsxd can be made arbitrarily large (as large as we please) by taking x sufficiently close to a, but not equal to a. Another notation for limx l a fsxd −` is fsxd l ` as x l a Again, the symbol ` is not a number, but the expression lim x l a fsxd −` is often read as “the limit of fsxd, as x approaches a, is infinity” or “fsxd becomes infinite as x approaches a” or “fsxd increases without bound as x approaches a” This definition is illustrated graphically in Figure 10. FIGURE 10 x l a f sxd −` y x=a y=ƒ a Intuitive Definition of an Infinite Limit Let f be a function defined on both sides of a, except possibly at a itself. Then

# CHAPTER 2    Limits and Derivatives

A similar sort of limit, for functions that become large negative as x gets close to a, is defined in Definition 5 and is illustrated in Figure 11. Let f be a function defined on both sides of a, except possibly at a itself. Then x l a fsxd −2` means that the values of fsxd can be made arbitrarily large negative by taking x sufficiently close to a, but not equal to a. The symbol limx l a fsxd −2` can be read as “the limit of fsxd, as x approaches a, is negative infinity” or “fsxd decreases without bound as x approaches a.” As an example we have x l

S2 1 x 2D −2` Similar definitions can be given for the one-sided infinite limits

x l a2 fsxd −` x l a1 fsxd −`

x l a2 fsxd −2` x l a1 fsxd −2` remembering that x l a2 means that we consider only values of x that are less than a, and similarly x l a1 means that we consider only x . a. Illustrations of these four cases are given in Figure 12. (d) lim ƒ=_` a y a+ a_ (c) lim ƒ=_` y a (a) lim ƒ=` y a a_ (b) lim ƒ=` a y a+ FIGURE 12

x l a fsxd −` x l a2 fsxd −` x l a1 fsxd −`

x l a fsxd −2` x l a2 fsxd −2` x l a1 fsxd −2` For instance, the y-axis is a vertical asymptote of the curve y −1yx 2 because limx l 0 s1yx 2d −`. In Figure 12 the line x −a is a vertical asymptote in each of the four cases shown. In general, knowledge of vertical asymptotes is very useful in sketching graphs. When we say a number is “large negative,” we mean that it is negative but its magnitude (absolute value) is large. y x=a y=ƒ a FIGURE 11 x l a f sxd −2` Definition Definition The vertical line x −a is called a vertical asymptote of the curve y −fsxd if at least one of the following statements is true:

SECTION 2.2 The Limit of a Function EXAMPLE 7 Does the curve y − 2x x 2 3 have a vertical asymptote? SOLUTION There is a potential vertical asymptote where the denominator is 0, that is, at x −3, so we investigate the one-sided limits there. If x is close to 3 but larger than 3, then the denominator x 2 3 is a small positive number and 2x is close to 6. So the quotient 2xysx 2 3d is a large positive number. [For instance, if x −3.01 then 2xysx 2 3d −6.02y0.01 −602.] Thus, intuitively, we see that x l 2x x 2 3 −` Likewise, if x is close to 3 but smaller than 3, then x 2 3 is a small negative number but 2x is still a positive number (close to 6). So 2xysx 2 3d is a numerically large negative number. Thus x l 2x x 2 3 −2` The graph of the curve y −2xysx 2 3d is given in Figure 13. According to Definition 6, the line x −3 is a vertical asymptote. ■ NOTE Neither of the limits in Examples 6 and 7 exist, but in Example 6 we can write limx l 0 s1yx 2d −` because fsxd l ` as x approaches 0 from either the left or the right. In Example 7, fsxd l ` as x approaches 3 from the right but f sxd l 2` as x approaches 3 from the left, so we simply say that limx l 3 fsxd does not exist. EXAMPLE 8 Find the vertical asymptotes of fsxd −tan x. SOLUTION Because tan x −sin x cos x there are potential vertical asymptotes where cos x −0. In fact, since cos x l 01 as x l sy2d2 and cos x l 02 as x l sy2d1, whereas sin x is positive (near 1) when x is near y2, we have x l sy2d2 tan x −` and x l sy2d1 tan x −2` This shows that the line x −y2 is a vertical asymptote. Similar reasoning shows that the lines x −y2 1 n, where n is an integer, are all vertical asymptotes of fsxd −tan x. The graph in Figure 14 confirms this. ■ Another example of a function whose graph has a vertical asymptote is the natural logarithmic function y −ln x. From Figure 15 we see that

x l 01 ln x −2` and so the line x −0 (the y-axis) is a vertical asymptote. In fact, the same is true for y −log b x provided that b . 1. (See Figures 1.5.11 and 1.5.12.) FIGURE 13 2x x-3 y= y x=3 FIGURE 14 y −tan x _ _ y π _π π 3π π 3π FIGURE 15 The y-axis is a vertical asymptote of the natural logarithmic function. y y=ln x

# CHAPTER 2    Limits and Derivatives

2.2 Exercises 1. Explain in your own words what is meant by the equation x l 2 f sxd −5 Is it possible for this statement to be true and yet f s2d −3? Explain. 2. Explain what it means to say that x l 12 f sxd −3 and lim x l11 f sxd −7 In this situation is it possible that limx l 1 f sxd exists? Explain. 3. Explain the meaning of each of the following.

(a) lim x l 23 f sxd −` (b) lim x l 41 f sxd −2` 4. Use the given graph of f to state the value of each quantity, if it exists. If it does not exist, explain why.

(a) lim x l 22 f sxd (b) lim x l 21 f sxd (c) lim x l 2 f sxd

(d) f s2d (e) lim x l 4 f sxd (f ) f s4d y 5. For the function f whose graph is given, state the value of each quantity, if it exists. If it does not exist, explain why.

(a) lim x l 1 f sxd (b) lim x l 32 f sxd (c) lim x l 31 f sxd

(d) lim x l 3 f sxd (e) f s3d y 6. For the function h whose graph is given, state the value of each quantity, if it exists. If it does not exist, explain why.

(a) x l 232hsxd (b) x l 231hsxd (c) lim x l 23hsxd

(d) hs23d (e) lim 02 hsxd (f ) lim x l 01 hsxd

(g) lim x l 0 hsxd (h) hs0d (i) lim x l 2 hsxd

( j) hs2d (k) lim x l 51hsxd (l) lim x l 52 hsxd y _2 _4 7. For the function t whose graph is shown, find a number a that satisfies the given description.

(a) lim x l a tsxd does not exist but tsad is defined.

(b) lim x l a tsxd exists but tsad is not defined.

(c) lim x l a2 tsxd and lim x l a1 tsxd both exist but lim x l a tsxd does not exist.

(d) lim x l a1 tsxd −tsad but lim x l a2 tsxd Þ tsad. y 8. For the function A whose graph is shown, state the following.

(a) lim x l23 Asxd (b) lim x l22 Asxd

(c) lim x l21 Asxd (d) lim x l21 Asxd

(e) The equations of the vertical asymptotes y _3 9. For the function f whose graph is shown, state the following.

(a) lim x l27 f sxd (b) lim x l23 f sxd (c) lim x l 0 f sxd

(d) lim x l 62 f sxd (e) lim x l 61 f sxd

SECTION 2.2 The Limit of a Function 17. x l 212 f sxd −0, x l 211 f sxd −1, lim x l 2 f sxd −3,

f s21d −2, f s2d −1 18. x l 232 f sxd −3, x l 231 f sxd −2, lim x l 32 f sxd −21,

x l 31 f sxd −2, f s23d −2, f s3d −0 19–22 Guess the value of the limit (if it exists) by evaluating the function at the given numbers (correct to six decimal places). 19. lim x l 3 x 2 2 3x x 2 2 9 ,

x −3.1, 3.05, 3.01, 3.001, 3.0001, 2.9, 2.95, 2.99, 2.999, 2.9999 20. lim x l 23 x 2 2 3x x 2 2 9 , x −22.5, 22.9, 22.95, 22.99, 22.999, 22.9999, 23.5, 23.1, 23.05, 23.01, 23.001, 23.0001 21. lim t l 0 e5t 2 1 t , t −60.5, 60.1, 60.01, 60.001, 60.0001 22. lim hl 0 s2 1 hd5 2 32 h , h −60.5, 60.1, 60.01, 60.001, 60.0001 23–28 Use a table of values to estimate the value of the limit. If you have a graphing device, use it to confirm your result graphically. 23. lim x l 4 ln x 2 ln 4 x 2 4

24. p l 21 1 1 p 9 1 1 p 15 25. lim

l 0 sin 3

tan 2

26. lim t l 0 5t 2 1 t 27. lim x l01 x x 28. lim x l01 x 2 ln x 29–40 Determine the infinite limit. 29. x l51 x 1 1 x 2 5 30. lim x l 52 x 1 1 x 2 5 31. lim x l x 2 sx 2 2d2 32. lim x l32 sx sx 2 3d5 33. lim x l 11 ln(sx 2 1) 34. lim x l 01 lnssin xd 35. xlsy2d1 1 x sec x 36. x l2 x cot x 37. lim x l x 2 1 2x x 2 2 2x 1 1 38. lim x l x 2 1 4x x 2 2 2x 2 3 39. lim xl0 sln x 2 2 x22d 40. lim xl01 S x 2 ln xD

(f ) The equations of the vertical asymptotes y _3 _7 10. A patient receives a 150-mg injection of a drug every 4 hours. The graph shows the amount f std of the drug in the blood­stream after t hours. Find t l 122 f std and lim t l 121 f std and explain the significance of these one-sided limits. t f(t) 11–12 Sketch the graph of the function and use it to determine the values of a for which limx l a f sxd exists. 11. f sxd −H e x x 2 1 ln x if x < 0 if 0 , x , 1 if x > 1 12. f sxd −H s 3 x sx 2 1d2 if x < 21 if 21 , x < 2 if x . 2 13–14 Use the graph of the function f to state the value of each limit, if it exists. If it does not exist, explain why. (a) lim x l 02 f sxd (b) lim x l 01 f sxd (c) lim x l 0 f sxd 13. f sxd −xs1 1 x22 14. f sxd −e1yx 2 2 e1yx 1 1 15–18 Sketch the graph of an example of a function f that satisfies all of the given conditions. 15. lim x l 12 f sxd −3, lim x l 11 f sxd −0, f s1d −2 16. lim x l 0 f sxd −4, lim x l 82 f sxd −1, lim x l 81 f sxd −23,

f s0d −6, f s8d −21 ;
