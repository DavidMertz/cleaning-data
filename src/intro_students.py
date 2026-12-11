import io
import polars as pl
import warnings
warnings.simplefilter('ignore')

raw = """
Student_No,Last_Name,First_Name,Favorite_Color,Age
1,Johnson,Mia,periwinkle,12
2,Lopez,Liam,blue-green,13
3,Lee,Isabella,<missing>,11
4,Fisher,Mason,gray,N/A
5,Gupta,Olivia,sepia,N/A
6,Robinson,Sophia,blue,12
"""

df = pl.read_csv(io.StringIO(raw))
