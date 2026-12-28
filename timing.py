"""Timing screen for a complementary switch pair, in integer nanoseconds."""
def gap_ticks(period, off_max, on_min, reserve=0):
    if any(type(x) is not int or x<0 for x in (period,off_max,on_min,reserve)) or not period:
        raise ValueError('Use nonnegative integer ns and a positive tick period')
    return max(0,(off_max+reserve-on_min+period-1)//period)

def both_directions(period,high,low,reserve):
    # Each tuple is (minimum turn-on, maximum turn-off).
    return max(gap_ticks(period,high[1],low[0],reserve),
               gap_ticks(period,low[1],high[0],reserve))
