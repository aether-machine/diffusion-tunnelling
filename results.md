## Results

### Summary

The simulation produced a clear **partial-transmission regime**. A localized packet propagated toward the suppressive barrier, weakened strongly inside it, and then re-formed as a smaller coherent peak beyond the barrier. This behavior is the main result of the experiment.

Rather than showing either full blocking or clean passage, the model exhibited an intermediate case consistent with a **tunneling analogue** in a continuous-medium picture.

### Representative run

For the tuned parameter set:

- `barrier_width = 4.0`
- `barrier_height = 0.40`
- `drift = 1.0`
- `trap_depth = 0.18`

the final diagnostics were approximately:

- **Transmission** `T ≈ 0.035`
- **Barrier occupancy** `B ≈ 0.276`
- **Peak beyond barrier** `≈ 0.25`

The reflection-like diagnostic is less physically interpretable in this toy model because the field includes local gain, so total norm is not conserved. For that reason, the most meaningful observables are the transmitted norm, the barrier occupancy, and the existence of a re-formed peak beyond the barrier.

### Interpretation of the representative run

These diagnostics support three conclusions:

1. **The barrier did not fully extinguish the packet.**  
   The nonzero transmission value shows that some structured content survived traversal of the suppressive region.

2. **The packet interacted continuously with the barrier region.**  
   The relatively high barrier occupancy indicates that the field did not simply vanish on one side and appear on the other. Instead, weakened structure persisted within the hostile region.

3. **A localized excitation re-formed beyond the barrier.**  
   The peak beyond the barrier was not just a diffuse tail. It appeared as a renewed localized maximum, suggesting re-condensation or re-stabilization of the packet.

Taken together, these results are most naturally read as **attenuation plus re-formation**, rather than classical over-the-barrier transport.

### Barrier-width dependence

A parameter scan over barrier width showed a rapid decline in transmission:

| Barrier width | Transmission `T` |
|---|---:|
| `3.0` | `≈ 0.147` |
| `4.0` | `≈ 0.035` |
| `6.0` | `≈ 0.001` |
| `8.0` | `≈ 0.00001` |

This is the strongest pattern in the experiment.

As the barrier becomes wider, the packet spends more distance in a region that suppresses its organization. Transmission then falls sharply, because less coherent structure survives to re-form beyond the barrier.

This behavior is qualitatively similar to standard tunneling models, in which transmission decreases very rapidly with barrier thickness.

### Conceptual significance

In this toy Model G / reaction-diffusion interpretation:

- the packet represents a localized organized excitation,
- the barrier represents a region where that excitation is dynamically disfavored,
- and transmission depends on whether enough organization survives for the excitation to re-stabilize on the far side.

The simulation therefore supports the following interpretation:

> tunneling can be represented as the partial decay of a localized field structure in an unfavorable region, followed by its re-stabilization beyond that region if sufficient coherence survives.

### Limitations

This model is a **conceptual analogue**, not a semiconductor-accurate tunneling simulation and not a derivation of quantum device physics.

Its value is narrower but still useful:

- it shows that a continuous-medium model can exhibit tunneling-like behavior,
- it reproduces the qualitative distinction between blocking, partial transmission, and re-formation,
- and it gives a dynamical interpretation of tunneling in terms of survival and recovery of organized structure.

### Takeaway

The central result of the experiment is that the “particle-like” packet behaved not like a hard object crossing a wall, but like an **organized process** whose persistence depends on medium conditions.

In that sense, the simulation suggests a different intuition for tunneling:

> not a discontinuous jump of a point object, but the weakened continuity and later recovery of a localized excitation across a hostile region.
