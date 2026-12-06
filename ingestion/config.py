COUNTRIES = [
    "POL",
    "GRC",
    "CZE",
    "EST",
    "FRA",
    "DEU"
]

INDICATORS = {
    # Economic performance
    "NY.GDP.PCAP.PP.KD": "GDP per capita, PPP",
    "NY.GDP.MKTP.KD.ZG": "GDP growth",

    # Labour market
    "SL.UEM.TOTL.ZS": "Unemployment",

    # Investment and trade
    "BX.KLT.DINV.WD.GD.ZS": "FDI net inflows (% GDP)",
    "NE.GDI.TOTL.ZS": "Gross capital formation (% GDP)",
    "NE.EXP.GNFS.ZS": "Exports of goods and services (% GDP)",

    # Debt
    "GC.DOD.TOTL.GD.ZS": "Central government debt (% GDP)",
    "DT.DOD.DECT.GN.ZS": "External debt stocks (% GNI)",
    "DT.TDS.DECT.EX.ZS": "Total debt service (% exports)",

    # Energy
    "EG.IMP.CONS.ZS": "Energy imports, net (% of energy use)",
    "EG.FEC.RNEW.ZS": "Renewable energy consumption (% of total final energy consumption)",
    "EG.USE.COMM.FO.ZS": "Fossil fuel energy consumption (% of total)",

    # Economic sectors: value added
    "NV.AGR.TOTL.ZS": "Agriculture value added (% GDP)",
    "NV.IND.TOTL.ZS": "Industry value added (% GDP)",
    "NV.SRV.TOTL.ZS": "Services value added (% GDP)",

    # Economic sectors: employment
    "SL.AGR.EMPL.ZS": "Employment in agriculture (% of total employment)",
    "SL.IND.EMPL.ZS": "Employment in industry (% of total employment)",
    "SL.SRV.EMPL.ZS": "Employment in services (% of total employment)",

    # Technology and innovation
    "GB.XPD.RSDV.GD.ZS": "R&D expenditure (% GDP)",
    "TX.VAL.TECH.MF.ZS": "High-technology exports (% of manufactured exports)",
    "TX.VAL.ICTG.ZS.UN": "ICT goods exports (% of total goods exports)",
    "IP.PAT.RESD": "Patent applications, residents",
    "IP.JRN.ARTC.SC": "Scientific and technical journal articles",
    "SP.POP.SCIE.RD.P6": "Researchers in R&D (per million people)",
}

START_YEAR = 1995
END_YEAR = 2025