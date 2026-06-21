# M5-SalaryCat

Arduino sketch for M5Stack Cardputer ADV. It shows a full-color Salary Cat animation forever after boot.

## Hardware

- Device: M5Stack Cardputer ADV
- MCU: ESP32-S3
- LCD: 1.14 inch ST7789V2 TFT, 240 x 135
- LCD pins from official PinMap: BL GPIO38, RST GPIO33, DC GPIO34, MOSI GPIO35, SCLK GPIO36, CS GPIO37

The sketch uses the `M5Cardputer` library, so these LCD pins are initialized by the board library.

## Arduino IDE

1. Install the ESP32 board package.
2. Install the `M5Cardputer` library from Library Manager.
3. Open `M5-SalaryCat.ino`.
4. Select `M5Cardputer`. If your IDE has a dedicated Cardputer ADV entry, use that instead.
5. Upload.

## Arduino CLI

Example compile command:

```powershell
arduino-cli --config-file D:\Projects\M5-SalaryCat\arduino-cli.yaml compile --fqbn "esp32:esp32:m5stack_cardputer:FlashSize=8M,PartitionScheme=default_8MB" D:\Projects\M5-SalaryCat
```

If your installed ESP32 package exposes a dedicated Cardputer ADV FQBN, use that instead.

## Regenerate Animation Header

The GIF source lives in `assets/jumping.gif`. Regenerate `salary_cat_animation.h` with:

```powershell
python .\tools\gif_to_rgb565_header.py .\assets\jumping.gif -o .\salary_cat_animation.h --size 124 --symbol SALARY_CAT
```

## Asset Source

Animation source: `Lumi-arta/desktop_cat/gifs/jumping.gif`.

That repository does not currently declare a clear open-source license. This is fine for a personal device build, but check permission before redistributing the converted frame header.
