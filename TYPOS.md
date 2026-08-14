# Typos on the drawing sheets

Every one of these is printed on the drawing sheet itself, and every one is
reproduced as printed in `tex/tables/` and `tex/figures/`, with a note in the
comment at the top of the file. None of them is a transcription error, and none
is an OCR artifact: the OCR text layer is not used as a source anywhere.

They are collected here so that the decision to correct any of them is a
deliberate one. Correcting a sheet would make this document depart from the
patent as granted, which is why the default is to leave them alone. The five
corrections in the Certificate of Correction are a different matter: those are
official, and they are already applied inline to the body text and the claims.

The body text and the claims are not covered here. They come from the USPTO
electronic full text and are reproduced as published.

## Wrong word or wrong spelling

| FIG. | Sheet | Printed | Evidently meant | File |
| --- | --- | --- | --- | --- |
| 11 | 11 | `FLU DATA` | FRU DATA | `tex/tables/tab-011.tex` |
| 12 | 12 | `PutChart` | PutChar | `tex/tables/tab-012.tex` |
| 12 | 12 | `ANNOUNCE THE PRESENT OF SERVER MANAGEMENT MEMBER` | THE PRESENCE OF | `tex/tables/tab-012.tex` |
| 21B | 22 | `SPINE ON RBOX_SCRATCH` | SPIN ON | `tex/tables/tab-022.tex` |
| 24B | 26 | `DATA/TIME` | DATE/TIME | `tex/tables/tab-026.tex` |
| 32A | 34 | `NON-VALATILE` | NON-VOLATILE | `tex/tables/tab-034.tex` |
| 71 | 81 | `EGG.` | e.g. | `tex/tables/tab-081.tex` |
| 78 | 87 | `IT'S CURRENT VALUE` | ITS | `tex/tables/tab-087.tex` |
| 79C | 90 | `DATE AND DINE IS DISPLAYED` | DATE AND TIME | `tex/tables/tab-090.tex` |
| 79C | 90 | `PILE TOO SHORT` | FILE TOO SHORT | `tex/tables/tab-090.tex` |
| 80 | 92 | `CLI_PASSWOWRD` | CLI_PASSWORD | `tex/tables/tab-092.tex` |
| 81 | 93 | `ROXY FORWARDING` | PROXY FORWARDING | `tex/tables/tab-093.tex` |
| 83A | 95 | `MicroprocesorSet` | Microprocessor Set | `tex/tables/tab-095.tex` |
| 83A | 95 | `MAT VOLATILE DATABASE` | THAT VOLATILE DATABASE | `tex/tables/tab-095.tex` |
| 83B | 96 | `ATTRIBUTE FTELDS(RAM)` | FIELDS | `tex/tables/tab-096.tex` |
| 83B | 96 | `IT'S OWN` | ITS OWN | `tex/tables/tab-096.tex` |
| 40 | 44 | `ONE OR MANY EVs.` | EV7s | `tex/figures/fig-044.tex` |
| 43A | 48 | `THR PARTITION COORDINATOR` | THE | `tex/figures/fig-048.tex` |
| 44 | 50 | `CONFIGURE-ROUTER-IN-PRGRESS` | IN-PROGRESS | `tex/figures/fig-050.tex` |
| 46A | 53 | `GET MOM ID CABLING, GET PA IO CABLING` | GET MBM IP CABLING, GET PBM IO CABLING | `tex/figures/fig-053.tex` |
| 46B | 54 | `(COMMAND ISSENT TO THE CMM)` | IS SENT | `tex/figures/fig-054.tex` |
| 46B | 54 | `THE CMM FACILIATES THE SROM LOAD` | FACILITATES | `tex/figures/fig-054.tex` |
| 46C | 55 | `EV#4 AND EV#5` | EV7#4 AND EV7#5 | `tex/figures/fig-055.tex` |
| 46D | 56 | lane labeled `CCMs IN HP#2` | CMMs | `tex/figures/fig-056.tex` |
| 62A | 71 | `ON THE SM LA` | SM LAN | `tex/figures/fig-071.tex` |
| 69 | 79 | `THE PMU SERVE'S UPGRADE FIRMWARE REQUEST` | SERVER'S | `tex/figures/fig-079.tex` |
| 23 | 24 | `PMU ERROR REPOPTs` | REPORTS | `tex/figures/fig-024.tex` |
| 30 | 32 | `48V Power Suplies` | SUPPLIES | `tex/figures/fig-032.tex` |
| 30 | 32 | `IO7Drawer - Partiotion 8` | PARTITION | `tex/figures/fig-032.tex` |
| 30 | 32 | `PCI slot 5 - ... deviced=0e00` | deviceid | `tex/figures/fig-032.tex` |
| 54 | 64 | `(RACK NUMBer>>2)` | NUMBER | `tex/figures/fig-064.tex` |
| 59 | 68 | `PROXY ART LIST` | PROXY ARP LIST | `tex/figures/fig-068.tex` |
| 50 | 60 | `TIMEOOUT INDICATES` | TIMEOUT | `tex/figures/fig-060.tex` |
| 50, 51 | 60, 61 | `EV7 FAILYRE/REPLACE` in both captions | FAILURE | `tex/figures/fig-060.tex`, `tex/figures/fig-061.tex` |
| 51 | 61 | `REOCHESTRATES` | REORCHESTRATES | `tex/figures/fig-061.tex` |
| 53 | 63 | `PARTITON COORDINATOR` | PARTITION | `tex/figures/fig-063.tex` |
| 76 | 85 | `OCP BUTTON LABLE EXAMPLE` | LABEL | `tex/figures/fig-085.tex` |
| 85 | 99 | `2P PMU/DEBUG TEMTINAL` | TERMINAL | `tex/figures/fig-099.tex` |
| 85 | 99 | `ETHERNET CONTROLL` | CONTROLLER | `tex/figures/fig-099.tex` |
| 89 | 103 | `MBM TO CMM COMMUNIICATION` | COMMUNICATION | `tex/figures/fig-103.tex` |
| 60, 93 | 69, 107 | `LAPTOP COMPUTOR` | COMPUTER | `tex/figures/fig-069.tex`, `tex/figures/fig-107.tex` |
| 52 | 62 | lane labeled `PBMO` | PBM0 | `tex/figures/fig-062.tex` |

## Wrong characters for IO7, I2C and hex

The sheets are lettered by hand, and in several places a digit stands where a
letter is meant. The glyphs differ from the surrounding letters on the sheet,
so these are the sheet's own, not a reading of ours.

| FIG. | Sheet | Printed | Meant | File |
| --- | --- | --- | --- | --- |
| 70 | 80 | `1-OXFFFE` | 0xFFFE | `tex/tables/tab-080.tex` |
| 83A | 95 | `EV7/I07` | IO7 | `tex/tables/tab-095.tex` |
| 83B | 96 | `107`, `l2C` | IO7, I2C | `tex/tables/tab-096.tex` |
| 87 | 101 | `12C` in the DEVICE TYPE column and the text | I2C | `tex/tables/tab-101.tex` |
| 100 | 114 | `ASSIGN 107 TO SUB PARTITION` | IO7 | `tex/tables/tab-114.tex` |
| 65 | 75 | `O.5 MB` | 0.5 MB | `tex/tables/tab-075.tex` |
| 65 | 75 | `mbmfm` with a stray prime | mbmfw | `tex/tables/tab-075.tex` |
| 29B | 31 | `INFORMATION EACH IO7 RISER` | INFORMATION ON EACH | `tex/figures/fig-031.tex` |
| 30 | 32 | `RIMMO`, `RIMMI` | RIMM0, RIMM1 | `tex/figures/fig-032.tex` |
| 30 | 32 | `Revision=O7`, `Serial No=IO2345` | 07, 102345 | `tex/figures/fig-032.tex` |
| 16, 19, 86 | 16, 19, 100 | `12C` for the interface, the bus, the driver and the table | I2C | `tex/figures/fig-016.tex`, `tex/figures/fig-019.tex`, `tex/figures/fig-100.tex` |
| 85 | 99 | `8584 12C INTERFACE`, `12C BUS` | I2C | `tex/figures/fig-099.tex` |
| 1 | 1 | `CPU OA` to `CPU OF` for the lower eight processors | 0A to 0F | `tex/figures/fig-001.tex` |

## Doubled and dropped words

| FIG. | Sheet | Printed | File |
| --- | --- | --- | --- |
| 27 | 28 | `THE PMUs PC CONNECTS` (for PMU's) | `tex/figures/fig-028.tex` |
| 27 | 28 | `THE CPUs THAT IS HAS GATHERED` (for that it has) | `tex/figures/fig-028.tex` |
| 42B | 47 | `THE STATE OF PARTITION THE TO RESET-IN-PROGRESS` | `tex/figures/fig-047.tex` |
| 42B | 47 | `ACCESSIBLE BY THE THE EV7` | `tex/figures/fig-047.tex` |
| 43A | 48 | `THE STATE OF PARTITION THE TO DIAGNOSTIC-IN-PROGRESS` | `tex/figures/fig-048.tex` |
| 43A | 48 | `WITH THE SET PARTITION SET` (for SET PARTITION STATE) | `tex/figures/fig-048.tex` |
| 45A | 51 | `EACH OF THE OTHER OTHER EV7s` | `tex/figures/fig-051.tex` |
| 45B | 52 | `THE MBMs RECORD THE THE STATE` | `tex/figures/fig-052.tex` |
| 62A | 71 | `THE ADDRESS OF THE TELNET SERVER FOR THE TELNET SERVER FOR THE PRIMARY EV7` | `tex/figures/fig-071.tex` |
| 63 | 73 | `PMU SERVER GIVES TO THE CURRENT BASE TIME` (for GIVES) | `tex/figures/fig-073.tex` |
| 63 | 73 | `PMU GIVE NEW TIME TO PMU SERVER` (for GIVES) | `tex/figures/fig-073.tex` |
| 69 | 79 | `T HE MBM STARTS A TFTP CLIENT` | `tex/figures/fig-079.tex` |
| 69 | 79 | `THE CMM REQUESTS THE THE FILES` | `tex/figures/fig-079.tex` |
| 72 | 82 | `AN ERROR ALERT TO ALL THE A PMUs` | `tex/figures/fig-082.tex` |
| 14 | 14 | `CSB_WRIT E`, spaced that way | `tex/tables/tab-014.tex` |
| 23 | 24 | `PMU REQUEST PROCESSING CONSISTS THAT ARE SERVICED BY THE PMU SERVER ITSELF` | `tex/figures/fig-024.tex` |
| 39A | 42 | `DEFAULTS ALL THE RESOURCES INTO ONE OPERATION.` | `tex/figures/fig-042.tex` |
| 51 | 61 | `WITHOUT THE FAILED EV.`, `WITH THE NEW EVs.` | `tex/figures/fig-061.tex` |
| 52 | 62 | `JOINING A ALREADY FORMED GROUP OF PROCESSOR` | `tex/figures/fig-062.tex` |
| 52 | 62 | `A DIFFERENT MEMBERSHIP LIST THAT THE GROUP IT HAS  JOINED` | `tex/figures/fig-062.tex` |
| 52 | 62 | `MBM3 GOES ITS A PASSIVE LISTENING STATE` | `tex/figures/fig-062.tex` |
| 85 | 99 | `BOX D` | `tex/figures/fig-099.tex` |

## Left in by the word processor

| FIG. | Sheet | Printed | File |
| --- | --- | --- | --- |
| 25 | 27 | `Error! Reference source not found.`, `Error! Bookmark not defined.` | `tex/tables/tab-027.tex` |
| 63 | 73 | `THE CURRENT BASE TIME IN ? FORMAT.`, the format never filled in | `tex/figures/fig-073.tex` |
| 18 | 18 | superscript 1 markers with no footnote text anywhere on the sheet | `tex/tables/tab-018.tex` |
| 22 | 23 | superscript 1 and 2 markers with no footnote text | `tex/tables/tab-023.tex` |
| 79B | 89 | `EACH DEVICE.1`, a footnote marker run into the text | `tex/tables/tab-089.tex` |

## Mangled beyond a single word

These are not one wrong word, so a correction would mean rewriting the cell.
They are transcribed exactly as they appear.

| FIG. | Sheet | What is printed | File |
| --- | --- | --- | --- |
| 65 | 75 | the SECTOR START cell of row 2, broken across lines and unbalanced | `tex/tables/tab-075.tex` |
| 79C | 90 | the device and module lists, quoted inconsistently; `IFCMMIN2` / `IFCMM IN2`; `THAT DEVICE..`; the time format `hh:l mm: ss` | `tex/tables/tab-090.tex` |
| 79D | 91 | module lists with unbalanced quotes | `tex/tables/tab-091.tex` |
| 80 | 92 | `THAT IS ALLOWED TO AT TIME OF CONNECTION.` | `tex/tables/tab-092.tex` |
| 83A, 83B | 95, 96 | `X(NOT DISTRIB UTED)`, split mid-word | `tex/tables/tab-095.tex`, `tex/tables/tab-096.tex` |
| 87 | 101 | rows 1 and 2 repeat error codes 1 and 2 | `tex/tables/tab-101.tex` |
| 30 | 32 | the PBM header line runs `MFGDate 0401000 Errors` together, and the power line reads `3.3.3V=3.1` | `tex/figures/fig-032.tex` |

## Not a typo, but worth knowing

- FIG. 29A (sheet 30) says `GET EEROM DATA`. That is the patent's own usual
  spelling: EEROM appears 12 times in the specification against 5 of EEPROM,
  so it is house style, not a slip on this sheet.
- FIG. 81 (sheet 93): the caption printed under the table on the sheet is
  `MODEMS KNOBS FOR CONNECTION TO CCI PORT`, which does not describe the
  table's contents.
- FIG. 44 (sheet 50): the second row ends without a closing full stop where
  every other row has one.
- The specification miscites FIGS. 62A and 62B as "FIGS. 62 and B". The
  drawing carries an extra `62` label so the reference still resolves; see the
  `alias` field in `tex/sheets.json`.
