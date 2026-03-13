GAME ENGINE
-----------
A custom 2D game and physics engine prototype built from scratch in Java, focused
on collider systems, geometric transformations, and real-time simulation.

This project was created as a learing and experimentation plateform to understand
how modern game engines hangle collision detection, object transformations, rendering,
and editor interatction without relying on existing engines such as Unity.

PROJECT OVERVIEW
----------------
During a related academic project, I implemented a collider system and realized that
collision handling represents a major portion of game engine complexity. Having prior
experience developing physics systems in Unity, this project was started to rebuild
those concepts from first principles using my own architecture and design decisions.

The long-term goal is to evolve this project into a fully functional 2D physics engine
capable of supporting interactive simulations and games.

FEATURES
--------

Current Features
-Custom 2D rendering using Java Swing
-Real-time update loop
-Polygon and circle collider creation
-Geometry-based collision system
-Object trasformation system
  -Translation
  -Rotation
  -Scaling
-Mouse-based interaction
-Raymarching visualization system
-Modular shape abstraction

In Progress
-Interactive editor
-Stable keyboard input handling
-Object manipulation tools (move / scale / rotate)

ENGINE ARCHITECTURE
-------------------
The engine is designed around modular geometric and transformation systems.

Core Concepts

Shapes
-Abstract shape system supporting polygons and circles
-Extensible collider representation

Colliders
-Collision detection implementated independently from rendering
-Designed to support future physics simulation

Transform System
Object implement transformation interfaces:
-Translatable
-Rotatable
-Scalable

This separation allows engine objects to share consistent spatial behavior

Update Loop
A continuous update loop drives:
-Rendering
-Input handling
-Object updates
-Simlation logic

RENDERING
---------
Rendering is performed using Java Swing graphics in a fully custom 2D
pipeline.

The Engine includes an experimental raymarching renderer, allowing visualization
of geometry and collider interaction concepts typically used in modern rendering
techniques.

EDITOR (Under Development)
--------------------------
The engine includes an in-progress editor intended to support:
-Object Selection
-Position manipulation
-Scaling
-Rotation
-Interactive scene editing

Current interaction is primarily mouse-based while keyboard input
systems are actively being improved.

GETTING STARTED
---------------
Requirements
-Java JDK installed
-Command line access

Compile
  javac RaymarcherRunner.java

Run
  Java RaymarcherRunner

PROJECT STATUS
--------------
Prototype / Learning Project

This engine is actively used to explore:
-Game engine architecture
-Collision system design
-Geometry and transformation math
-Interactive editor development

Engineering Challenges
Current development challenges include:

-Designing a stable interactive editor architecture
-Reliable keyboard input handling within Swing
-Maintaining clean separation between rendering, input, and
 simulation sytems

These challenges directly mirror problems encountered in professional
engine development enviroments.

ROADMAP / FUTURE WORK
---------------------
Planned imporvements include:
-Physics simulation system
-Improved input framework
-Scene management
-Editor usability improvements
-Expanding collider support
-Performance optimizations
-Game-ready simulation features

WHAT I LEARNED
--------------
This project strengthened understanding of:
-Collision detection fundamentals
-Engine architecutre design
-Transformation mathematics
-Real-time rendering loops
-Separation of engine subsystems
-Challenges behind commercial game engine

LICENSE
-------
This project is intedned for educational and portfolio use.
