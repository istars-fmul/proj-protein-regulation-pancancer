
import sys
import pandas as pd

# Teach modern Pandas to use the old .append method via pd.concat
def append_patch(self, other, ignore_index=False, verify_integrity=False, sort=False):
    return pd.concat([self, other], ignore_index=ignore_index, verify_integrity=verify_integrity, sort=sort)

pd.DataFrame.append = append_patch

# Call the original Oncobox engine after the patch is applied
from oncoboxlib.calculate_scores import main

if __name__ == '__main__':
    sys.exit(main())
