# Render 3D Techniques: Cinema Look, Reel Budget

Learned 2026-12-28 from Ahmed screenshot of khaam.hq list of 12 techniques.
Original playbook in our words. The list is a menu, not a checklist:
pick the two or three techniques that change what the viewer feels, fake
the rest cheaply, and never let render time eat the delivery deadline.

## The twelve, what each buys and its cheap reel version

1. Instancing: one geometry drawn thousands of times in one draw call
   (city blocks, particles, stars, product copies). Cheap: reuse one
   mesh or sprite with per instance transform and color. First tool for
   scale, almost free.
2. PBR Materials: physically based roughness, metallic, normal maps, so
   metal looks metal and plastic looks plastic under any light. Cheap:
   two parameters only, roughness for highlight size, metallic for tint.
   Wrong PBR is why renders look like toys.
3. Ray Tracing: true reflections, refraction, soft shadows, global light.
   Expensive. Cheap fake: mirrored scene under a glossy floor, blurred
   contact shadow blob, one bounce gradient. Reserve real tracing for a
   hero product shot, low samples plus denoiser.
4. Subdivision Surface: low poly cage smoothed into organic form at render
   time. Cheap: smooth shading plus enough segments on the silhouette
   only. Watch creases where hard edges must stay hard.
5. Feather Groom: thousands of guided strands or cards for feathers, fur,
   hair. Cheap: alpha cards or line particles along a flow field, density
   by distance. Never groom what the camera cannot resolve.
6. Inverse Kinematics: end effector target drives joint chain, for arms,
   legs, robot limbs, camera rigs. Cheap: two bone analytic IK covers
   most reel motion. Pole vector decides elbow direction, set it first.
7. Rayleigh Scattering: blue sky, orange sunset, aerial perspective from
   wavelength dependent scattering. Cheap: vertical gradient by sun
   height plus distance haze toward horizon color. Instant mood.
8. Emission: surfaces that glow and light neighbors. Cheap: emissive
   color plus bloom or additive halo sprite. Glow sells energy, neon,
   screens. Keep one emissive hero, not everything.
9. Volumetric Light: visible light shafts through fog, dust, windows.
   Cheap: translucent cone or quad with gradient and noise, additive.
   Real volumetrics only when the shaft is the subject.
10. Motion Blur: shutter integration smears fast motion, removes strobing.
    Cheap: accumulate 4 to 8 subframes or directional blur by velocity.
    Half frame shutter (180 degrees) is the cinema default.
11. Quaternion Rotation: gimbal lock free rotation, smooth interpolation
    (slerp) between orientations. Use for camera, product turntable,
    any tumbling object. Euler angles only for single axis spins.
12. ACES Tone Mapping: filmic curve rolls off highlights, keeps saturated
    color from clipping to white. Apply last, after lighting, before
    export. Render bright, tone map once, never grade a clipped frame.

## Order of operations for a reel visual

1. Block scene with instancing and simple shapes. Silhouette first.
2. Set sun and sky (Rayleigh gradient), then PBR roughness and metallic.
3. Add one emission hero and one volumetric shaft if the mood needs it.
4. Animate with quaternion slerp and IK targets, not per joint keys.
5. Fake reflections and contact shadows before considering ray tracing.
6. Motion blur subframes, ACES tone map, then captions and brand last.

## Budget gates

- Estimate render seconds per frame before committing. A 13.5 second reel
  at 30 fps is 405 frames; 2 seconds a frame is 13.5 minutes, 20 seconds
  a frame is over two hours. Fake or cut until the math fits the deadline.
- Preview at quarter resolution, judge composition and light, then final.
- Inspect three frames (start, middle, end) at full size before delivery:
  clipping, banding in sky gradient, text contrast over brightest frame.
- Arabic text stays flat and readable over the 3D layer, never rotated in
  3D, contrast checked against the brightest background frame.
- No technique claim in client copy unless it is really in the render.
  Say cinematic look, not ray traced, when reflections are faked.

## Applied 2026-12-28

Sample reel visual rendered locally with numpy and PIL, no Blender:
instanced cube city in one geometry pass, PBR style specular by
roughness, mirrored floor reflection fake, subdivided smooth sphere,
feather particle groom, two bone IK chain, Rayleigh sunset gradient,
emissive ring with halo, volumetric light cone, 6 subframe motion blur,
quaternion tumble, ACES tone mapping on the final frame.
File: ~/workspace/your_files/reels-studio/3d-techniques/sample-3d-techniques.mp4
