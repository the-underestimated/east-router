import pandas as pd
import numpy as np
import re
from datetime import date

def readReadinessData(readinessFilePath, WG):
    match WG:
        case 1:
            WG1ChatMaker = pd.read_excel(readinessFilePath, sheet_name='WG 1 JT NEW', skiprows=9)
            WG1ChatMaker = WG1ChatMaker.replace(r'^\s*$', pd.NA, regex=True)
            WG1ChatMaker = WG1ChatMaker.replace('#REF!', pd.NA)
            WG1ChatMaker = WG1ChatMaker.dropna(axis=0, how='all')
            WG1ChatMaker = WG1ChatMaker.dropna(axis=1, how='all')
            WG1ChatMaker['AIRCRAFT STATUS'] = WG1ChatMaker['AIRCRAFT STATUS'].ffill()
            WG1ChatMaker['AC REG'] = WG1ChatMaker['AC REG'].ffill()

            importantColumns = ["RESTRICTION I", 'RESTRICTION II', 'RESTRICTION III', 'REDUCE CYCLE ENGINE']

            colsToDrop = [
                col for col in WG1ChatMaker.columns
                if col not in importantColumns and WG1ChatMaker[col].isna().all()
            ]

            WG1ChatMaker = WG1ChatMaker.drop(columns=colsToDrop)
            WG1ChatMaker = WG1ChatMaker[WG1ChatMaker['AC REG'].str.contains('PK', regex=True, na=False)]
            WG1ChatMaker['WG'] = 1

            excludeStatus = [
                'AIRCRAFT MAINTENANCE',
                'AIRCRAFT AOG'
            ]
            pattern = '|'.join(excludeStatus)
            WG1ChatMaker = WG1ChatMaker[~WG1ChatMaker['AIRCRAFT STATUS'].str.contains(pattern, regex=True, na=False)]

            WG1Clean = WG1ChatMaker[WG1ChatMaker['AIRCRAFT STATUS'] == 'A. CLEAN AIRCRAFT']

            WG1Clean = WG1Clean.drop(columns='NO')
            WG1Clean = WG1Clean.reset_index(drop=True)
            WG1Clean['AIRCRAFT STATUS'] = 'CLEAN AIRCRAFT'
            WG1Clean['DUE DATE'] = pd.to_datetime(WG1Clean['DUE DATE'], errors='coerce')
            WG1Clean['REMAIN DAYS'] = WG1Clean['DUE DATE'] - pd.Timestamp.today().normalize()
            cleanCountWG1 = len(WG1Clean)

            WG1WithDMI = WG1ChatMaker[WG1ChatMaker['AIRCRAFT STATUS'] == 'B. AIRCRAFT WITH DMI']
            WG1WithDMI = WG1WithDMI.drop('NO', axis=1)
            WG1WithDMI = WG1WithDMI.reset_index(drop=True)
            WG1WithDMI['AIRCRAFT STATUS'] = 'AIRCRAFT WITH DMI'
            WG1WithDMI['DUE DATE'] = pd.to_datetime(WG1WithDMI['DUE DATE'], errors='coerce')
            WG1WithDMI['REMAIN DAYS'] = WG1WithDMI['DUE DATE'] - pd.Timestamp.today().normalize()
            DMICountWG1 = len(WG1WithDMI)

            WG1WithCDL = WG1ChatMaker[WG1ChatMaker['AIRCRAFT STATUS'] == 'C.AIRCRAFT WITH CDL']
            WG1WithCDL = WG1WithCDL.drop('NO', axis=1)
            WG1WithCDL = WG1WithCDL.reset_index(drop=True)
            WG1WithCDL['AIRCRAFT STATUS'] = 'AIRCRAFT WITH CDL'
            WG1WithCDL['DUE DATE'] = pd.to_datetime(WG1WithCDL['DUE DATE'], errors='coerce')
            WG1WithCDL['REMAIN DAYS'] = WG1WithCDL['DUE DATE'] - pd.Timestamp.today().normalize()
            CDLCountWG1 = len(WG1WithCDL)

            WG1GoodData = pd.concat([WG1Clean, WG1WithDMI, WG1WithCDL], ignore_index=True)
            WG1GoodData['DUE DATE'] = WG1GoodData['DUE DATE'].dt.strftime('%d %b %Y')
            WG1GoodData = WG1GoodData.rename({'DMI CAT':'DMI CATEGORY', 'AC REG':'AC REGISTRATION', 'DEFFER STATUS': 'DEFER STATUS', 'REMAIN DAYS':'REMAINING DAYS'}, axis=1)
            return WG1GoodData

        case 2:
            WG2ChatMaker = pd.read_excel(readinessFilePath, sheet_name='WG 2 JT NEW', skiprows=9)
            WG2ChatMaker = WG2ChatMaker.replace(r'^\s*$', pd.NA, regex=True)
            WG2ChatMaker = WG2ChatMaker.replace('#REF!', pd.NA)
            WG2ChatMaker = WG2ChatMaker.dropna(axis=0, how='all')

            importantColumnS = ["RESTRICTION I", 'RESTRICTION II', 'RESTRICTION III', 'REDUCE CYCLE ENGINE']

            colsToDrop = [
                col for col in WG2ChatMaker.columns
                if col not in importantColumnS and WG2ChatMaker[col].isna().all()
            ]

            WG2ChatMaker = WG2ChatMaker.drop(columns=colsToDrop)
            WG2ChatMaker['AIRCRAFT STATUS'] = WG2ChatMaker['AIRCRAFT STATUS'].ffill()
            WG2ChatMaker['REG. A/C'] = WG2ChatMaker['REG. A/C'].ffill()
            WG2ChatMaker['RESTRICTION I'] = WG2ChatMaker['RESTRICTION I'].fillna('').astype(str) + ' ' + WG2ChatMaker['RESTRICTION II'].fillna('').astype(str) + ' ' + WG2ChatMaker['RESTRICTION III'].fillna('').astype(str) + ' ' + WG2ChatMaker['REDUCE CYCLE ENGINE'].fillna('').astype(str)
            WG2ChatMaker = WG2ChatMaker.drop(['REDUCE CYCLE ENGINE', 'RESTRICTION II', 'RESTRICTION III'], axis=1)

            WG2ChatMaker['RESTRICTION I'] = WG2ChatMaker['RESTRICTION I'].replace(r'^\s*$', pd.NA, regex=True)
            WG2ChatMaker = WG2ChatMaker[WG2ChatMaker['REG. A/C'].str.contains('PK', regex=True, na=False)]
            WG2ChatMaker['WG'] = 2

            excludeStatus = [
                'AIRCRAFT MAINTENANCE',
                'AIRCRAFT AOG'
            ]
            pattern = '|'.join(excludeStatus)
            WG2ChatMaker = WG2ChatMaker[~WG2ChatMaker['AIRCRAFT STATUS'].str.contains(pattern, regex=True, na=False)]

            WG2Clean = WG2ChatMaker[WG2ChatMaker['AIRCRAFT STATUS'] == 'A. CLEAN AIRCRAFT']

            WG2Clean = WG2Clean.drop(columns='NO')
            WG2Clean = WG2Clean.reset_index(drop=True)
            WG2Clean['AIRCRAFT STATUS'] = 'CLEAN AIRCRAFT'
            WG2Clean['DUE DATE'] = pd.to_datetime(WG2Clean['DUE DATE'], errors='coerce')
            WG2Clean['REMAIN DAYS'] = WG2Clean['DUE DATE'] - pd.Timestamp.today().normalize()
            cleanCountWG2 = len(WG2Clean)

            WG2WithDMI = WG2ChatMaker[WG2ChatMaker['AIRCRAFT STATUS'] == 'B. AIRCRAFT WITH DMI']
            WG2WithDMI = WG2WithDMI.drop('NO', axis=1)
            WG2WithDMI = WG2WithDMI.reset_index(drop=True)
            WG2WithDMI['AIRCRAFT STATUS'] = 'AIRCRAFT WITH DMI'
            WG2WithDMI['DUE DATE'] = pd.to_datetime(WG2WithDMI['DUE DATE'], errors='coerce')
            WG2WithDMI['REMAIN DAYS'] = WG2WithDMI['DUE DATE'] - pd.Timestamp.today().normalize()
            DMICountWG2 = len(WG2WithDMI)

            WG2WithCDL = WG2ChatMaker[WG2ChatMaker['AIRCRAFT STATUS'] == 'C. AIRCRAFT WITH CDL']
            WG2WithCDL = WG2WithCDL.drop('NO', axis=1)
            WG2WithCDL = WG2WithCDL.reset_index(drop=True)
            WG2WithCDL['AIRCRAFT STATUS'] = 'AIRCRAFT WITH CDL'
            WG2WithCDL['DUE DATE'] = pd.to_datetime(WG2WithCDL['DUE DATE'], errors='coerce')
            WG2WithCDL['REMAIN DAYS'] = WG2WithCDL['DUE DATE'] - pd.Timestamp.today().normalize()
            CDLCountWG2 = len(WG2WithCDL)

            WG2GoodData = pd.concat([WG2Clean, WG2WithDMI, WG2WithCDL], ignore_index=True)
            WG2GoodData['DUE DATE'] = WG2GoodData['DUE DATE'].dt.strftime('%d %b %Y')
            WG2GoodData = WG2GoodData.rename({'DMI CAT':'DMI CATEGORY', 'REG. A/C':'AC REGISTRATION', 'DEFER': 'DEFER STATUS', 'REMAIN DAYS': 'REMAINING DAYS', 'RESTRICTION I': 'RESTRICTION', 'STA':'STATION', 'DMI NO.':'DMI NO'}, axis=1)
            WG2GoodData = WG2GoodData.dropna(subset=['DEFER STATUS'])
            return WG2GoodData

        case 3:
            WG3ChatMaker = pd.read_excel(readinessFilePath, sheet_name='WG 3 JT NEW', skiprows=9)
            WG3ChatMaker = WG3ChatMaker.replace(r'^\s*$', pd.NA, regex=True)
            WG3ChatMaker = WG3ChatMaker.replace('#REF!', pd.NA)
            WG3ChatMaker = WG3ChatMaker.dropna(axis=0, how='all')
            WG3ChatMaker['AIRCRAFT STATUS'] = WG3ChatMaker['AIRCRAFT STATUS'].ffill()
            WG3ChatMaker['REGISTRATION A/C'] = WG3ChatMaker['REGISTRATION A/C'].ffill()

            importantColumns = ["RESTRICTION I", 'RESTRICTION II', 'RESTRICTION III', 'REDUCE CYCLE ENGINE']

            colsToDrop = [
                col for col in WG3ChatMaker.columns
                if col not in importantColumns and WG3ChatMaker[col].isna().all()
            ]
            WG3ChatMaker = WG3ChatMaker.drop(columns=colsToDrop)
            WG3ChatMaker = WG3ChatMaker[WG3ChatMaker['REGISTRATION A/C'].str.contains('PK', regex=True, na=False)]
            WG3ChatMaker['WG'] = 3

            excludeStatus = [
                'AIRCRAFT MAINTENANCE',
                'AIRCRAFT AOG'
            ]
            pattern = '|'.join(excludeStatus)
            WG3ChatMaker = WG3ChatMaker[~WG3ChatMaker['AIRCRAFT STATUS'].str.contains(pattern, regex=True, na=False)]

            WG3Clean = WG3ChatMaker[WG3ChatMaker['AIRCRAFT STATUS'] == 'A. CLEAN AIRCRAFT']

            WG3Clean = WG3Clean.drop(columns='NO')
            WG3Clean = WG3Clean.reset_index(drop=True)
            WG3Clean['AIRCRAFT STATUS'] = 'CLEAN AIRCRAFT'
            WG3Clean['DUE DATE'] = pd.to_datetime(WG3Clean['DUE DATE'], errors='coerce')
            WG3Clean['REMAIN DAYS'] = WG3Clean['DUE DATE'] - pd.Timestamp.today().normalize()
            cleanCountWG3 = len(WG3Clean)

            WG3WithDMI = WG3ChatMaker[WG3ChatMaker['AIRCRAFT STATUS'] == 'B. AIRCRAFT WITH DMI']
            WG3WithDMI = WG3WithDMI.drop('NO', axis=1)
            WG3WithDMI = WG3WithDMI.reset_index(drop=True)
            WG3WithDMI['AIRCRAFT STATUS'] = 'AIRCRAFT WITH DMI'
            WG3WithDMI['DUE DATE'] = pd.to_datetime(WG3WithDMI['DUE DATE'], errors='coerce')
            WG3WithDMI['REMAIN DAYS'] = WG3WithDMI['DUE DATE'] - pd.Timestamp.today().normalize()
            DMICountWG3 = len(WG3WithDMI)

            WG3WithCDL = WG3ChatMaker[WG3ChatMaker['AIRCRAFT STATUS'] == 'C. AIRCRAFT WITH CDL']
            WG3WithCDL = WG3WithCDL.drop('NO', axis=1)
            WG3WithCDL = WG3WithCDL.reset_index(drop=True)
            WG3WithCDL['AIRCRAFT STATUS'] = 'AIRCRAFT WITH CDL'
            WG3WithCDL['DUE DATE'] = pd.to_datetime(WG3WithCDL['DUE DATE'], errors='coerce')
            WG3WithCDL['REMAIN DAYS'] = WG3WithCDL['DUE DATE'] - pd.Timestamp.today().normalize()
            CDLCountWG3 = len(WG3WithCDL)

            WG3GoodData = pd.concat([WG3Clean, WG3WithDMI, WG3WithCDL], ignore_index=True)

            WG3GoodData['DUE DATE'] = WG3GoodData['DUE DATE'].dt.strftime('%d %b %Y')
            WG3GoodData = WG3GoodData.drop('REMAIN (DAYS)', axis=1)
            WG3GoodData = WG3GoodData.rename({'DMI CAT':'DMI CATEGORY', 'REGISTRATION A/C':'AC REGISTRATION', 'DEFER': 'DEFER STATUS', 'REMAIN DAYS': 'REMAINING DAYS', 'RESTRICTION I': 'RESTRICTION'}, axis=1)
            WG3GoodData = WG3GoodData.dropna(subset=['DEFER STATUS'])
            return WG3GoodData

        case 13:
            WG13ChatMaker = pd.read_excel(readinessFilePath, sheet_name='WG 13 330 ', skiprows=8)
            WG13ChatMaker = WG13ChatMaker.replace(r'^\s*$', pd.NA, regex=True)
            WG13ChatMaker = WG13ChatMaker.replace('#REF!', pd.NA)
            WG13ChatMaker = WG13ChatMaker.dropna(axis=0, how='all')
            WG13ChatMaker = WG13ChatMaker.dropna(axis=1, how='all')

            WG13ChatMaker['AIRCRAFT STATUS'] = WG13ChatMaker['AIRCRAFT STATUS'].ffill()
            WG13ChatMaker['REG'] = WG13ChatMaker['REG'].ffill()

            importantColumns = ["RESTRICTION I", 'RESTRICTION II', 'RESTRICTION III', 'REDUCE CYCLE ENGINE']

            colsToDrop = [
                col for col in WG13ChatMaker.columns
                if col not in importantColumns and WG13ChatMaker[col].isna().all()
            ]
            WG13ChatMaker = WG13ChatMaker.drop(columns=colsToDrop)
            WG13ChatMaker = WG13ChatMaker[WG13ChatMaker['REG'].str.contains('PK', regex=True, na=False)]
            WG13ChatMaker = WG13ChatMaker[~WG13ChatMaker['REG'].str.contains('PK-LDW', na=False)]

            WG13ChatMaker['WG'] = 13

            excludeStatus = [
                'A/C MAINTENACE',
                'TOTAL READINESS',
                'SERVICEABLE'
            ]
            pattern = '|'.join(excludeStatus)
            WG13ChatMaker = WG13ChatMaker[~WG13ChatMaker['AIRCRAFT STATUS'].str.contains(pattern, regex=True, na=False)]

            WG13Clean = WG13ChatMaker[WG13ChatMaker['AIRCRAFT STATUS'] == 'A. CLEAN']

            WG13Clean = WG13Clean.drop(columns='NO')
            WG13Clean = WG13Clean.reset_index(drop=True)
            WG13Clean['AIRCRAFT STATUS'] = 'CLEAN AIRCRAFT'
            WG13Clean['DUE DATE'] = pd.to_datetime(WG13Clean['DUE DATE'], errors='coerce')
            WG13Clean['REMAIN DAYS'] = WG13Clean['DUE DATE'] - pd.Timestamp.today().normalize()
            cleanCountWG13 = len(WG13Clean)

            WG13WithDMI = WG13ChatMaker[WG13ChatMaker['AIRCRAFT STATUS'] == 'B. WITH DMI']
            WG13WithDMI = WG13WithDMI.drop('NO', axis=1)
            WG13WithDMI = WG13WithDMI.reset_index(drop=True)
            WG13WithDMI['AIRCRAFT STATUS'] = 'AIRCRAFT WITH DMI'
            WG13WithDMI['DUE DATE'] = pd.to_datetime(WG13WithDMI['DUE DATE'], errors='coerce')
            WG13WithDMI['REMAIN DAYS'] = WG13WithDMI['DUE DATE'] - pd.Timestamp.today().normalize()
            DMICountWG13 = len(WG13WithDMI)

            WG13WithCDL = WG13ChatMaker[WG13ChatMaker['AIRCRAFT STATUS'] == 'C. AIRCRAFT WITH CDL']
            WG13WithCDL = WG13WithCDL.drop('NO', axis=1)
            WG13WithCDL = WG13WithCDL.reset_index(drop=True)
            WG13WithCDL['AIRCRAFT STATUS'] = 'AIRCRAFT WITH CDL'
            WG13WithCDL['DUE DATE'] = pd.to_datetime(WG13WithCDL['DUE DATE'], errors='coerce')
            WG13WithCDL['REMAIN DAYS'] = WG13WithCDL['DUE DATE'] - pd.Timestamp.today().normalize()
            CDLCountWG13 = len(WG13WithCDL)

            WG13GoodData = pd.concat([WG13Clean, WG13WithDMI, WG13WithCDL], ignore_index=True)

            WG13GoodData['DUE DATE'] = WG13GoodData['DUE DATE'].dt.strftime('%d %b %Y')
            WG13GoodData = WG13GoodData.drop('REMAIN DAYS', axis=1)
            WG13GoodData = WG13GoodData.rename({'REG':'AC REGISTRATION', 'DEFER': 'DEFER STATUS', 'DMI CAT':'DMI CATEGORY', 'REFF MEL/CDL':'ATA CHAPTER', 'DMI NO.':'DMI NO', 'STA':'STATION'}, axis=1)
            return WG13GoodData

def mergeACData(group):

    statuses = group['AIRCRAFT STATUS'].tolist()

    # DMI takes priority
    if 'AIRCRAFT WITH DMI' in statuses:
        final_status = 'AIRCRAFT WITH DMI'

        remarks = (
            group.loc[
                group['AIRCRAFT STATUS'] == 'AIRCRAFT WITH DMI',
                'REMARKS'
            ]
            .dropna()
            .astype(str)
        )

        remarks = remarks[
            remarks.str.strip() != ''
        ]

        if len(remarks) > 0:
            final_remarks = '; '.join(remarks)
        else:
            final_remarks = 'NIL'

    else:
        # No DMI means CLEAN
        final_status = 'CLEAN AIRCRAFT'
        final_remarks = 'NIL'

    return pd.Series({
        'WG': group['WG'].iloc[0],
        'AC REGISTRATION': group.name,
        'AIRCRAFT STATUS': final_status,
        'REMARKS': final_remarks
    })

def ACStatus(dataReadiness):
    dataACStatus = dataReadiness[['WG', 'AC REGISTRATION', 'AIRCRAFT STATUS', 'REMARKS']].reset_index(drop=True)

    dataACStatus['AC REGISTRATION'] = dataACStatus['AC REGISTRATION'].str[0:6]

    # Clean aircraft always has NIL remarks
    dataACStatus.loc[dataACStatus['AIRCRAFT STATUS'] == 'CLEAN AIRCRAFT','REMARKS'] = 'NIL'

    ACWithDMI = (dataACStatus.groupby('AC REGISTRATION')['AIRCRAFT STATUS'].transform(lambda x: x.eq('AIRCRAFT WITH DMI').any()))

    dataACStatus = dataACStatus[ACWithDMI &(dataACStatus['AIRCRAFT STATUS'] == 'AIRCRAFT WITH DMI')|~ACWithDMI].copy()

    dataACStatus.loc[dataACStatus['AIRCRAFT STATUS'] == 'AIRCRAFT WITH CDL','AIRCRAFT STATUS'] = 'CLEAN AIRCRAFT'

    dataACStatus.loc[dataACStatus['AIRCRAFT STATUS'] == 'CLEAN AIRCRAFT','REMARKS'] = 'NIL'

    dataACStatus = (dataACStatus.groupby('AC REGISTRATION', sort=False).apply(mergeACData).reset_index(drop=True))

    dataACStatus = dataACStatus[['AC REGISTRATION', 'REMARKS']].reset_index(drop=True)
    return dataACStatus

def readEastRouteMessage(message):
    # ---------------------------------------------------------
    # 1. Only take the section containing the numbered locations
    # ---------------------------------------------------------
    locationSection = re.split(r'\bNote\s*:',message,flags=re.IGNORECASE)[0]

    # ---------------------------------------------------------
    # 2. Find each numbered location
    # ---------------------------------------------------------
    locationPattern = re.compile(r'(?m)^\s*(\d+)\.\s*([A-Z0-9]+(?:-[A-Z0-9]+)?)\s*$')
    locations = list(locationPattern.finditer(locationSection))

    # ---------------------------------------------------------
    # 3. Extract Location + Aircraft
    # ---------------------------------------------------------
    data = []

    for i, match in enumerate(locations):
        locationNumber = match.group(1)
        location = match.group(2)

        # Get text between this location and the next location
        start = match.end()

        if i + 1 < len(locations):
            end = locations[i + 1].start()
        else:
            end = len(locationSection)

        aircraft_section = locationSection[start:end]

        # Find lines beginning with "-"
        aircraft_lines = re.findall(
            r'(?m)^\s*-\s*(.+?)\s*$',
            aircraft_section
        )

        for aircraft in aircraft_lines:

            # Remove WhatsApp formatting such as *LKH*
            aircraft = aircraft.replace("*", "").strip()

            # Convert LQT -> PK-LQT
            if re.fullmatch(r'L[A-Z0-9]{2}', aircraft):
                aircraft = "PK-" + aircraft

            data.append({
                "No": len(data) + 1,
                "Location": location,
                "AC used": aircraft
            })

        # ---------------------------------------------------------
        # 4. Create DataFrame
        # ---------------------------------------------------------
        locationACData = pd.DataFrame(data)
        locationACData = locationACData.drop(locationACData.columns[0], axis=1)
        return locationACData

def createDataMaster(locationACData, dataACStatus):
    dataMasterEastRoute = pd.merge(locationACData, dataACStatus, left_on='AC used', right_on='AC REGISTRATION', how='left')
    dataMasterEastRoute = dataMasterEastRoute[['Location', 'AC used', 'REMARKS']]

    # Aircraft with a PK- registration should have NIL if Remarks is missing/empty
    isAircraft = dataMasterEastRoute["AC used"].str.startswith("PK-", na=False)
    isMissingRemarks = (dataMasterEastRoute["REMARKS"].isna()| dataMasterEastRoute["REMARKS"].astype(str).str.strip().eq(""))

    dataMasterEastRoute.loc[isAircraft & isMissingRemarks,"REMARKS"] = "NIL"

    return dataMasterEastRoute

def createWAMessage(dataMasterEastRoute, whatsAppMessage, WAMessageDate):
    # =====================================================
    # Indonesian month names
    # =====================================================

    bulan = ["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]

    formattedDate = (f"{WAMessageDate.day} "f"{bulan[WAMessageDate.month - 1]} "f"{WAMessageDate.year}")


    # =====================================================
    # HEADER
    # =====================================================
    outputMessage = (
        "Selamat Malam,\n"
        "Berikut registrasi pesawat yang akan digunakan untuk "
        "rute non HUB di area Timur dan Internasional "
        f"{formattedDate} setelah final aircraft rotation :\n\n"
    )


    # =====================================================
    # EXTRACT LOCATION SECTION
    #
    # Everything between the header and "Note :"
    # =====================================================
    locationSection = re.split(r'\bNote\s*:',whatsAppMessage,maxsplit=1,flags=re.IGNORECASE)[0]


    # =====================================================
    # FIND NUMBERED LOCATIONS
    # =====================================================

    locationPattern = re.compile(r'(?m)^\s*(\d+)\.\s*([A-Z0-9]+(?:-[A-Z0-9]+)?)\s*$')

    locations = list(locationPattern.finditer(locationSection))


    # =====================================================
    # GENERATE LOCATION SECTION
    # =====================================================

    locationNumber = 1

    for i, match in enumerate(locations):

        location = match.group(2)

        # Get text belonging to this location
        start = match.end()

        if i + 1 < len(locations):
            end = locations[i + 1].start()
        else:
            end = len(locationSection)

        aircraftSection = locationSection[start:end]


        # Find aircraft lines
        aircraftLines = re.findall(
            r'(?m)^\s*-\s*(.+?)\s*$',
            aircraftSection
        )


        output += f"{locationNumber}. {location}\n"


        for aircraft in aircraftLines:

            aircraft = aircraft.replace("*", "").strip()


            # ---------------------------------------------
            # Aircraft registration
            # ---------------------------------------------

            if re.fullmatch(r'L[A-Z0-9]{2}', aircraft):

                ac_registration = "PK-" + aircraft


                # Look up remarks
                matching_rows = dataMasterEastRoute[dataMasterEastRoute["AC REGISTRATION"] == ac_registration]


                if len(matching_rows) > 0:

                    remarks = matching_rows.iloc[0]["REMARKS"]

                    if (pd.isna(remarks)or str(remarks).strip() == ""):
                        remarks = "NIL"
                    else:
                        remarks = str(remarks).strip()

                else:
                    remarks = "NIL"


                output += (f"- {aircraft} ✅️ {remarks}\n")


            # ---------------------------------------------
            # No Ops / anything that isn't an aircraft
            # ---------------------------------------------

            else:

                output += f"- {aircraft}\n"


        output += "\n"

        location_number += 1


    # =====================================================
    # NEED DAILY CHECK
    # =====================================================

    dailyCheckMatch = re.search(r'Note\s*:\s*NEED DAILY CHECK(.*?)(?=\n\s*Terima kasih|\Z)',whatsAppMessage,flags=re.IGNORECASE | re.DOTALL)


    if dailyCheckMatch:

        dailyCheckSection = dailyCheckMatch.group(1)

        output += "Note : NEED DAILY CHECK\n"


        # Find each daily-check line
        dailyCheckLines = re.findall(
            r'(?m)^\s*-\s*(.+?)\s*$',
            dailyCheckSection
        )


        for line in dailyCheckLines:

            line = line.strip()


            # ---------------------------------------------
            # Check if line contains PK- registration
            # ---------------------------------------------

            ACMatch = re.search(r'\bPK-[A-Z0-9]+\b',line)


            # ---------------------------------------------
            # No aircraft registration = No Ops
            # ---------------------------------------------

            if not ACMatch:

                output += f"- {line}\n"
                continue


            ac_registration = ACMatch.group(0)


            # ---------------------------------------------
            # Look up remarks
            # ---------------------------------------------

            matchingRows = dataMasterEastRoute[dataMasterEastRoute["AC REGISTRATION"] == ac_registration]


            if len(matchingRows) > 0:

                remarks = matchingRows.iloc[0]["REMARKS"]

                if (pd.isna(remarks)or str(remarks).strip() == ""):
                    remarks = "NIL"
                else:
                    remarks = str(remarks).strip()

            else:

                remarks = "NIL"


            # ---------------------------------------------
            # Add result
            # ---------------------------------------------

            output += (
                f"- {line} ✅️ {remarks}\n"
            )


    # =====================================================
    # FOOTER
    # =====================================================

    output += "\nTerima kasih"
    return output