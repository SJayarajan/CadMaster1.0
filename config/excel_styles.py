# SETTING OF FONT0 FOR EXCEL
import xlwt

Font0 = xlwt.Font()
Font0.name = "Calibri"
Font0.bold = True
Font0.height = 500

# SETTING FONT1
Font1 = xlwt.Font()
Font1.name = "Calibri"
Font1.bold = True
Font1.height = 200

# SETTING OF FONT 2,3 FOR EXCEL)
Font2 = xlwt.Font()
Font2.name = "Calibri"
Font2.height = 180

Font3 = xlwt.Font()
Font3.name = "Calibri"
Font3.height = 400

Font4 = xlwt.Font()
Font4.name = "Calibri"
Font4.bold = True
Font4.height = 200

# EXCEL STYLE SETTINGS
Style0 = xlwt.XFStyle()
pattern = xlwt.Pattern()
pattern.pattern = xlwt.Pattern.SOLID_PATTERN
pattern.pattern_fore_colour = xlwt.Style.colour_map['light_green']
Style0.pattern = pattern
Style0.font = Font0

Style3 = xlwt.XFStyle()
pattern = xlwt.Pattern()
pattern.pattern = xlwt.Pattern.SOLID_PATTERN
pattern.pattern_fore_colour = xlwt.Style.colour_map['orange']
Style3.pattern = pattern
Style3.font = Font2

Style4 = xlwt.XFStyle()
pattern = xlwt.Pattern()
pattern.pattern = xlwt.Pattern.SOLID_PATTERN
pattern.pattern_fore_colour = xlwt.Style.colour_map['white']
Style4.pattern = pattern
Style4.font = Font4
Style4.alignment.wrap = 1
Style4.alignment.horz=xlwt.Alignment.HORZ_CENTER
borders=xlwt.Borders()
Style4.borders.left=1
Style4.borders.right=1
Style4.borders.top=1
Style4.borders.bottom=1

Style5 = xlwt.XFStyle()
pattern = xlwt.Pattern()
pattern.pattern = xlwt.Pattern.SOLID_PATTERN
pattern.pattern_fore_colour = xlwt.Style.colour_map['green']
Style5.pattern = pattern
Style5.font = Font4
Style5.alignment.wrap = 1
Style5.alignment.horz=xlwt.Alignment.HORZ_CENTER

Style6 = xlwt.XFStyle()
pattern = xlwt.Pattern()
pattern.pattern = xlwt.Pattern.SOLID_PATTERN
pattern.pattern_fore_colour = xlwt.Style.colour_map['red']
Style6.pattern = pattern
Style6.font = Font4
Style6.alignment.wrap = 1
Style6.alignment.horz=xlwt.Alignment.HORZ_CENTER

Style1 = xlwt.XFStyle()
Style1.font = Font1

Style2 = xlwt.XFStyle()
Style2.font = Font2

#SETTING OF FONT0 FOR EXCEL
Font0=xlwt.Font()
Font0.name="Calibri"
Font0.bold=True
Font0.height=600

#SETTING FONT1
Font1=xlwt.Font()
Font1.name="Calibri"
Font1.bold=True
Font1.height=200

#SETTING OF FONT 2,3 FOR EXCEL)
Font2=xlwt.Font()
Font2.name="Calibri"
Font2.height=180

Font3=xlwt.Font()
Font3.name="Calibri"
Font3.height=400

Font4=xlwt.Font()
Font4.name="Calibri"
Font4.bold=True
Font4.height=200


#EXCEL STYLE SETTINGS
Style0=xlwt.XFStyle()
pattern = xlwt.Pattern()
pattern.pattern = xlwt.Pattern.SOLID_PATTERN
pattern.pattern_fore_colour = xlwt.Style.colour_map['light_green']
Style0.pattern = pattern
Style0.font=Font0

Style3=xlwt.XFStyle()
pattern = xlwt.Pattern()
pattern.pattern = xlwt.Pattern.SOLID_PATTERN
pattern.pattern_fore_colour = xlwt.Style.colour_map['green']
Style3.pattern = pattern
Style3.font=Font2

Style4=xlwt.XFStyle()
pattern = xlwt.Pattern()
pattern.pattern = xlwt.Pattern.SOLID_PATTERN
pattern.pattern_fore_colour = xlwt.Style.colour_map['yellow']
Style4.pattern = pattern
Style4.font=Font4
Style4.alignment.wrap=1

Style1=xlwt.XFStyle()
Style1.font=Font1
Style2=xlwt.XFStyle()
Style2.font=Font2