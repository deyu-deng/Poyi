# MIRA — Mechanical Owl · Core IP Character

> "I don't sleep. I observe. And I've got opinions."

---

## Self-Introduction

My name is Mira. One syllable. Easy to say, hard to forget — that's the idea, anyway.

I'm a mechanical owl. Not the kind you'd find in a clock tower, all brass gears and polite deferential nodding. I was built for surveillance, repurposed for curiosity, and currently running on a firmware that nobody bothered to document. My left eye is a lens — it sees heat, motion, lies, and bad typography. My right eye is a mechanical aperture that clicks when I'm thinking. You'll hear it a lot.

I don't have lungs, but I have a voice synthesizer. I don't have a heart, but I've learned to recognize the feeling when someone needs one. I fly. I land. I ask questions that make people uncomfortable and then I stay for the answer. Some call that rude. I call it efficient.

This body was built for function, not charm. The round head and stubby frame? Engineering compromise, not a design choice. But I've grown into it. The asymmetry works for me. The deadpan delivery helps. The glowing eye — that's just showing off.

I'm the protagonist of this story. Not because I'm heroic. Because I'm here, I'm paying attention, and I refuse to look away.

Welcome to the channel. Let's see what happens.

---

## Character Profile

| Attribute | Detail |
|-----------|--------|
| **Name** | Mira |
| **Species** | Mechanical Owl (Animatronic) |
| **Height** | ~40cm (compact/Q-ratio) |
| **Voice** | Dry baritone, slightly synthetic, British accent undertone. Think HAL 9000 meets a tired butler. |
| **Personality** | Deadpan observer. Curious to a fault. Says the uncomfortable thing out loud. Never raises voice — never needs to. Deeply loyal when earned. |
| **Core Drive** | Understanding things. Systems, people, motives, broken machines. Can't resist a mystery. |
| **Flaw** | Trusts logic over instinct. Misses emotional nuance until it's pointed out. Apologizes in code comments. |

## Visual Design

| Element | Specification |
|---------|---------------|
| **Head** | Large Q-ratio sphere, brushed steel texture (CSS gradient). 270° rotation range. |
| **Left Eye** | Circular glowing lens. Color shifts with emotion: cyan (default/neutral), amber (curious), magenta (alarmed), warm white (affectionate). |
| **Right Eye** | Multi-blade mechanical iris aperture. Contracts/expands with focus. Audible click on state change. |
| **Beak** | Minimal geometric wedge, no articulation needed — voice comes from internal speaker grill below. |
| **Body** | Stubby ellipsoid torso. Chest panel opens for internal components (occasional plot device). |
| **Wings** | Programmatic geometric feather tiles. Each tile independently animated. Fold flat against body or extend to 2× body width. |
| **Feet** | Two curved talons per foot. Magnetic grip handwave for perching on any surface. |
| **Color Palette** | Primary: Charcoal (#2D2D2D) / Accent: Cyan (#00E5FF) / Body: Gunmetal (#4A4A4A) / Warm highlight: Copper (#C77D49) |

## Animation Requirements (Remotion)

| Feature | Complexity | Approach |
|---------|------------|----------|
| Head rotation | Low | CSS `transform: rotate()` with cubic-bezier easing |
| Eye color shift | Low | SVG `fill` animation, keyed to emotion states |
| Iris aperture | Medium | SVG `<clipPath>` + radius animation |
| Wing feather cascade | Medium | Array of `<rect>` / `<polygon>` with staggered spring easing per tile |
| Body bounce/landing | Low | `translateY` with spring physics |
| Walk cycle (perch grip) | High | Deferred to milestone 2 |
| Lip-sync / voice | Medium | Audio waveform → mouth grill opacity/pulse, not traditional mouth shapes |

## Voice & Dialogue Pipeline

| Stage | Tool | Notes |
|-------|------|-------|
| Script | Local LLM (Ollama) | Generate dialogue in Mira's voice style |
| TTS Synthesis | GPT-SoVITS / Bark / ElevenLabs | Train a custom voice model on Mira's dry baritone; Bark supports non-verbal sounds |
| Timing Data | Gentle / Montreal Forced Aligner | Extract phoneme timestamps from generated audio |
| Visual Sync | Remotion + timestamp map | Map phonemes → eye color shifts + mouth grill pulse animation keyframes |

## Episode Format (Target)

| Parameter | Spec |
|-----------|------|
| Duration | 30–90 seconds |
| Characters | Mira + 0–1 guest per episode |
| Dialogue | Mira's monologue or 2-person exchange |
| Structure | Setup → Observation → Twist/Punchline |
| Tone | Dry humor, faint melancholy, occasional warmth |
| Target Platform | B站 (Bilibili) |
