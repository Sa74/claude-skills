# bolder

For a README that tells instead of shows: claims without proof, a wall of
text before anything to look at. "Bolder" means more evidence, not more
decoration.

## Steps

1. **Find the claims.** Every sentence that asserts something a reader
   would want to see ("fast", "simple setup", "beautiful UI", "supports X").
2. **Replace each with proof** from the project: a screenshot of the
   feature, a measured number with its command, a real output block, a
   minimal example. Capture what you can run; mark what you can't.
   A recorded measurement that names its machine and command stays: a
   re-run on other hardware doesn't contradict it. Show both, each with
   its machine.
3. **Cut what is left unproven**, or rephrase it to what is true.
4. **Lead with the strongest evidence**, right under the one-line
   description.
5. **Run `audit`.** No banned decoration may be introduced.

## Output

The edited README and new assets, then one line per change:
`<claim> → <evidence or cut>`.
