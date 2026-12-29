# Dated decimal transcription correction (2026-12-28)

The sealed cycle36 numerical output taylor.json has n31
full_multireturn_lower_e12=21736091178256 and
true_nonzero_contact_multireturn_lower_e12=19656091178256.
They mean 21.736091178256 and 19.656091178256, respectively.
The original prose accidentally transcribed these as 21.73609178
and 19.65609178. Safe earlier-cycle thresholds are
>21.73609117 and >19.65609117. The source scripts, hashes,
and first-return bound .001428822 were unaffected. The previous
seal is not modified; this separate correction receipt records
the precision correction. Cycle37's new higher lower thresholds
are derived directly from the independently recalculated raw V
bounds and the safe cycle36 first-return bounds, and do not use
the incorrect decimal.
