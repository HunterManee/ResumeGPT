OVERVIEW
--------
SlimbClimb is a custom physics-driven character system develped in Unity, focusing on
implementing modular movement mechanics and physics-based interaction rather than
relying solely on built-in engine behaviors.

The project explores custom motion handling, spatical reasoning, and extensible
movement logic through a structured architecture separating math utilities, player state
management, and environment interaction systems.

ARICTECTURE OVERVIEW
--------------------
The system is composed of several independent layers:

Math Layer
Custom math utilities provide reusable abstractions for vector and matrix operations:
- MathM.cs
- MathV.cs
This Layer enables controlled manipulation of movement calculations and orientation
logic.

PLAYER SYSTEM
-------------
The player is implemented as a modular system consisting of:
- Player Brain (decision/control logic)
- Orientation and transformation system
- Component-based player structure

Key modules:
- NewPlayerBrain.cs
- NewPlayerMatrix.cs
- NewPlayerOrientation.cs

MOVEMENT FRAMEWORK
------------------
Movement behavior uses an extensible architecture:
- Base movement interface (MovementScript.cs)
- Specialized movement implemenations:
    - DefaultMovement
    - Side
    - Slide
    - Corner
This alows new movement types to be introduced without modifying core player logic.

ENVIRONMENT INTERACTION
-----------------------
Environment navigation and interaction are handled through
- NewEnvironmentBrain
- Neavigation systems controlling spatial behavior.

ENGINEERING FOCUS
-----------------
- Custom character controller design
- Modular movement systems
- Physics-based interaction logic
- Vector and matrix mathematics
- Extensible architecture design

ENGINEERING CHALLENGES
----------------------
- Designing movement systems that remain modular while sharing common physics
  logic.
- Maintaining predictable motion behvior while handling different movement states.
- Structuring math abstractions for reuse across multiple systems.
