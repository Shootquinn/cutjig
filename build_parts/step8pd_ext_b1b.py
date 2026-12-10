"""Batch B1b helper (Step 8.75.11, rail): a PartDesign::LinearPattern of a Hole (or Pad, Pocket) along a sketch axis. Candidate for step8pd."""


def linear(body, feature, length, count, label, direction_sketch_axis="H_Axis", sketch=None, reversed_=False):
    """PartDesign::LinearPattern of `feature`: `count` occurrences over `length` mm along `direction_sketch_axis` (H_Axis or V_Axis) of `sketch`.
    length and occurrences are the edit handles (Length is the first-to-last distance). A Transformed feature does not take the Tip itself."""
    lp = body.newObject("PartDesign::LinearPattern", label)
    lp.Originals = [feature]
    lp.Direction = (sketch, [direction_sketch_axis])
    lp.Reversed = reversed_
    lp.Length = length
    lp.Occurrences = count
    lp.Refine = True
    body.Tip = lp
    return lp
