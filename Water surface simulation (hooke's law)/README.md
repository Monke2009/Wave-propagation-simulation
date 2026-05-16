MY 6TH PROJECT: WAVE PROPAGATION SIMULATION

After my failed experiment with applying harmonial oscillation to simulate a somewhat realistic wave propagation simulation. I realized that Hooke's law might be it. So this is my implementation.

As you have already known, there is a certain stiffness to a spring which means the further it stretches, the more force it creates that pulls the string back to its original position k, in this case, I assumed no collision will happen between the spring and itself which can quite accurately replicate an osicllation since there will be nothing to stop the spring from following it's momentum to the other side until the pull force wins that momentum and pull it back again. The springs gradually lose their velocity and become still after a few dampings.

For propagation, you would want to separate the propagation into forward and backward propagation. You iterate through every spring, which would be affected by the strengths of every horizontal wave speed multiplied by the difference between the heights of two adjacent waves. There is one interesting detail here, which is that the propagation works quite similarly to FABRIK.

# How to run:
- Open cmd, type pip install pygame.
- Run the code.

# How to use:
- Click on areas you want to create waves, and enjoy.

Thank you