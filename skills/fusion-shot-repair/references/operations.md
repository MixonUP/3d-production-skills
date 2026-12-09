# Choose a repair test

| Defect | Test |
| --- | --- |
| A sign slips behind a foreground post | Track the visible plane, add a holdout for the post, inspect the frame where the sign returns. |
| A beauty EXR appears unexpectedly dark | Check input and viewer transforms, then compare an unchanged patch in the same color space. |
| A material matte changes at a cut | Inspect channels and frame numbering at both sides of the cut. Use independent mattes if the receiving node cannot decode the requested channels. |
| A cloth patch stretches near a fold | Place reference frames on both sides of the fold. Use a second track or replacement patch where the original texture disappears. |

For integration into a timeline see [film postproduction](../../film-postproduction/SKILL.md). The [Blackmagic training library](https://www.blackmagicdesign.com/products/davinciresolve/training) includes Fusion projects for practicing planar replacement.
