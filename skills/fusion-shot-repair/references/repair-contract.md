# Replacing part of a moving shot

Record the source version, timeline frame rate, source in/out and available handles. Mark the first frame where the defect appears and the last frame where it can be seen. Preserve an untouched branch of the shot in the comp.

For a planar replacement, find a frame with enough visible texture to anchor the track. Attach the replacement and inspect corners through the fastest movement. Add foreground holdouts where a person or object crosses the replacement. When a fold reveals a previously hidden surface, review that portion separately.

Keep the original pixels outside the editable region by compositing the repair over the source. The blend boundary can include the object's old edge, new motion blur or a legitimate contact shadow. Identify the intended influence of the patch before comparing images.

View the full sequence at normal speed and step through occlusions. In the same color space, compare the pre-compression composite against the original outside the allowed repair area. Check the delivery export for edge noise and timing, then retain the comp and a bypass frame for review.

Practice with the planar-tracking material in the [Blackmagic Visual Effects Guide](https://documents.blackmagicdesign.com/UserManuals/DaVinci-Resolve-20-Fusion-Visual-Effects.pdf).
