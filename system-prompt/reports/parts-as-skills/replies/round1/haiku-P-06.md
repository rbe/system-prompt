The printer is most likely fine. Your colleague's prints work, so the printer and the toner in it probably work too. The problem is most likely on your laptop: the printer driver or the print queue, possibly changed by Sunday's Windows update. I cannot check your laptop, so this is a likely cause, not a confirmed one.

**Why I doubt the toner**

Your colleague prints fine from the same printer with the same toner. A bad toner would affect everyone. A new toner can still cause blank pages if its protective tape was left on or it is not seated correctly, so check that too.

**What to try, in this order**

1. **Print a test page from the laptop.** Open Settings > Bluetooth & devices > Printers & scanners, select the printer, and choose Print test page. If it comes out blank, the problem is on the laptop side.
2. **Remove and add the printer again.** In the same settings page, remove the printer, then choose Add device. Make sure you connect it the same way your colleague does, by network address or by USB.
3. **Check the driver.** A Windows update can replace the manufacturer's driver with a generic one. Compare the driver with your colleague's (Printer properties > Advanced > Driver). If they differ, install the driver for your exact model from the manufacturer's website.
4. **Restart the print spooler.** Open services.msc, find Print Spooler, and choose Restart. Then try printing again.
5. **Check the toner.** Make sure the protective tape is removed and the cartridge is fully seated. Print a configuration or test page from the printer's own menu. If that prints correctly, the printer works, and the fault is on the laptop side.
6. **If the problem started exactly after Sunday's update and steps 1 to 4 do not help,** ask your IT team whether that update can be removed or rolled back.

If the test page is still blank after steps 2 and 3, tell me the printer model and whether it connects by network or USB. Then I can give you more specific steps.
