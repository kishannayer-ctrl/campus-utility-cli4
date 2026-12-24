import os
PORTAL_TOKEN = os.getenv("CAMPUS_TOKEN")
def is_eligible(cie_marks):
    return cie_marks >= 20
