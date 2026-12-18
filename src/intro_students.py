import io
import polars as pl
import warnings
warnings.simplefilter('ignore')

raw = """
Student_No,Last_Name,First_Name,Favorite_Color,Age
1,Johnson,Mia,periwinkle,12
2,Lopez,Liam,blue-green,13
3,Lee,Isabella,,11
4,Fisher,Mason,gray,
"""

df = pl.read_csv(io.StringIO(raw))
