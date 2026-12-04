# 9.3 Separable Equations

m d 2s dt 2 −m dv dt −f svd where v −vstd and s −sstd represent the velocity and position of the object at time t, respectively. For example, think of a boat moving through the water. (a) Suppose that the resisting force is proportional to the velocity, that is, f svd −2kv, k a positive constant. (This model is appropriate for small values of v.) Let vs0d −v0 and ss0d −s0 be the initial values of v and s. Determine v and s at any time t. What is the total distance that the object travels from time t −0 ? (b) For larger values of v a better model is obtained by supposing that the resisting force is proportional to the square of the velocity, that is, f svd −2kv2, k . 0. (This model was first proposed by Newton.) Let v0 and s0 be the initial values of v and s. Determine v and s at any time t. What is the total distance that the object travels in this case? 53. Allometric Growth In biology, allometric growth refers to relationships between sizes of parts of an organism (skull length and body length, for instance). If L1std and L2std are the sizes of two organs in an organism of age t, then L1 and L2 satisfy an allometric law if their specific growth rates are proportional: 1 L1 dL1 dt −k 1 L2 dL2 dt

where k is a constant. (a) Use the allometric law to write a differential equation relating L1 and L2 and solve it to express L1 as a function of L2. (b) In a study of several species of unicellular algae, the proportionality constant in the allometric law relating B (cell biomass) and V (cell volume) was found to be k −0.0794. Write B as a function of V. 54. A model for tumor growth is given by the Gompertz equation dV dt −asln b 2 ln VdV

where a and b are positive constants and V is the volume of the tumor measured in mm3.

(a) The loss of a small amount of heat DQ from the seawater causes a thin layer of thickness Dh of water at the ice/water interface to freeze. The mass density D (measured in kgym3) of seawater varies with temperature, but at the interface we can assume that the temperature is constant (near 0°C) and hence D is constant. Let L be the latent heat of seawater, defined as the amount of heat loss required to freeze 1 kg of the water. Show that Dh < s1yLADdDQ and hence

dh dQ − 1 LAD

(b) Use the Chain Rule to write the differential equation

dh dt − k LDh sTw 2 Tad

and explain why this equation predicts the fact that thin ice grows more rapidly than thick ice, and thus a crack in ice tends to “heal” and the thickness of an ice field tends to become uniform over time. (c) If the thickness of the ice at time t −0 is h0 , find a model for the ice thickness at any time t by solving the differential equation in part (b). Source: Adapted from M. Freiberger, “Maths and Climate Change: The Melting Arctic,” Plus (2008): http://plus.maths.org/content/maths-andclimate-change-melting-arctic. Accessed March 9, 2019.

57. Escape Velocity According to Newton’s Law of Universal Gravitation, the gravitational force on an object of mass m that has been projected vertically upward from the earth’s surface is

F − mtR 2 sx 1 Rd2

where x −xstd is the object’s distance above the surface at time t, R is the earth’s radius, and t is the acceleration due to gravity. Also, by Newton’s Second Law, F −ma −msdvydtd and so

m dv dt −2 mtR 2 sx 1 Rd2

(a) Suppose a rocket is fired vertically upward with an initial velocity v0. Let h be the maximum height above the surface reached by the object. Show that v0 −Î 2tRh R 1 h

[Hint: By the Chain Rule, m sdvydtd −mv sdvydxd.] (b) Calculate ve −lim h l ` v0. This limit is called the escape velocity for the earth. (Another method of finding escape velocity is given in Exercise 7.8.77.) (c) Use R −6370 km and t −9.8 mys2 to calculate ve in meters per second and in kilometers per second. (a) Find a family of solutions for tumor volume as a function of time. (b) Find the solution that has an initial tumor volume of Vs0d −1 mm3.

55. Let Astd be the area of a tissue culture at time t and let M be the final area of the tissue when growth is complete. Most cell divisions occur on the periphery of the tissue and the number of cells on the periphery is proportional to sAstd. So a reasonable model for the growth of tissue is obtained by assuming that the rate of growth of the area is jointly proportional to sAstd and M 2 Astd. (a) Formulate a differential equation and use it to show that the tissue grows fastest when Astd −1 3M. (b) Solve the differential equation to find an expression for Astd. Use a computer to perform the integration.

56. Sea Ice Many factors influence the formation and growth of sea ice. In this exercise we develop a simplified model that describes how the thickness of sea ice is affected over time by the temperatures of the air and ocean water. As we commented in Section 1.2, a good model simplifies reality enough to permit mathematical calculations but is accurate enough to provide valuable conclusions. Consider a column of air/ice/water as shown in the figure. Let’s assume that the temperature Ta (in °C) at the ice/air interface is constant (with Ta below the freezing point of the ocean water) and that the temperature Tw at the ice/water interface also remains constant (where Tw is greater than the water’s freezing point).

Thin layer of water freezes as heat escapes Heat escapes through the ice air

ice

water h

Energy transfers upward through the ice from the warmer seawater to the colder air in the form of heat Q, measured in joules (J). By Fourier’s law of heat conduction, the rate of heat transfer dQydt satisfies the differential equation

dQ dt −kA h sTw 2 Tad

where k is a constant called the thermal conductivity of the ice, A is the (horizontal) cross-sectional area (in m2 ) of the column, and h is the ice thickness (in m).

If water (or other liquid) drains from a tank, we expect that the flow will be greatest at first (when the water depth is greatest) and will gradually decrease as the water level decreases. But we need a more precise mathematical description of how the flow decreases in order to answer the kinds of questions that engineers ask: How long does it take for a tank to drain completely? How much water should a tank hold in order to guarantee a certain minimum water pressure for a sprinkler system? Let hstd and Vstd be the height and volume of water in a tank at time t. If water drains through a hole with area a at the bottom of the tank, then Torricelli’s Law says that

1 dV dt −2as2th where t is the acceleration due to gravity. So the rate at which water flows from the tank is proportional to the square root of the water height.

1. (a) Suppose the tank is cylindrical with height 2 m and radius 1 m and the hole is circular with radius 1 inch. If we take t −9.8 mys2, show that h satisfies the differential equation

dh dt −20.0004 s20h

(b) Solve this equation to find the height of the water at time t, assuming the tank is full at time t −0. (c) How long will it take for the water to drain completely?

2. Because of the rotation and viscosity of the liquid, the theoretical model given by Equation 1 isn’t quite accurate. Instead, the model

2 dh dt −ksh

 is often used and the constant k (which depends on the physical properties of the liquid) is determined from data concerning the draining of the tank. (a) Suppose that a hole is drilled in the side of a cylindrical bottle and the height h of the water (above the hole) decreases from 10 cm to 3 cm in 68 seconds. Use Equation 2 to find an expression for hstd. Evaluate hstd for t −10, 20, 30, 40, 50, 60. (b) Drill a 4-mm hole near the bottom of the cylindrical part of a two-liter plastic softdrink bottle. Attach a strip of masking tape marked in centimeters from 0 to 10, with 0 corresponding to the top of the hole. With one finger over the hole, fill the bottle with water to the 10-cm mark. Then take your finger off the hole and record the values of hstd for t −10, 20, 30, 40, 50, 60 seconds. (You will probably find that it takes 68 seconds for the level to decrease to h −3 cm.) Compare your data with the values of hstd from part (a). How well did the model predict the actual values?

3. In many parts of the world, the water for sprinkler systems in large hotels and hospitals is supplied by gravity from cylindrical tanks on or near the roofs of the buildings. Suppose such a tank has radius 3 m and the diameter of the outlet is 6 cm. An engineer has to guarantee that the water pressure at the tank outlet will be at least 104 kPa for a period of 10 minutes. (When a fire happens, the electrical system might fail and it could take up to 10 minutes for the emergency generator and fire pump to be activated.) How tall should the engineer specify the tank to be in order to make such a guarantee? (Use the fact that the water pressure at a depth of d meters is P −10d kilopascals. See Section 8.3.) © Richard Le Borne, Dept. Mathematics, Tennessee Technological University Problem 2(b) is best done as a classroom demonstration or as a group project with three students in each group: a timekeeper to call out seconds, a bottle keeper to estimate the height every 10 seconds, and a recordkeeper to record these values. APPLIED PROJECT HOW FAST DOES A TANK DRAIN?
