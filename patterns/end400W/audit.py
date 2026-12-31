"""Reuse the independent calculations of lift400W for the remaining ten placements."""
if __package__:
    from . import check
else:
    import check
from lift400W import audit


if __name__=="__main__":
    audit.run(check)
