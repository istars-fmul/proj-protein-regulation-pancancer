import sys
import pandas as pd

# Compatibility patch: map deprecated DataFrame.append() to pd.concat() for modern Pandas
def append_patch(self, other, ignore_index=False, verify_integrity=False, sort=False):
    return pd.concat([self, other], ignore_index=ignore_index, verify_integrity=verify_integrity, sort=sort)

pd.DataFrame.append = append_patch

# Execute the original Oncobox scoring engine
from oncoboxlib.calculate_scores import main

if __name__ == '__main__':
    sys.exit(main())
