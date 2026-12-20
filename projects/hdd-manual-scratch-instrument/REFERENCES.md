# HMSI Research References

Accessed 2026-12-20. References inform the architecture; they do not prove this specific prototype works.

1. Daisy, “Let's Build a Turntable Synth!” (2026-08-27). Demonstrates a sampler controlled by a hand-operated interface; explains position/speed, reverse playback and use of an encoder with a host audio engine. https://daisy.audio/blogs/seeds-n-circuits/turntable-synth
2. MIDIbox, “MB-Scratch Controller.” Describes optical quadrature sensing, direction/speed extraction and MIDI control for scratch interfaces. https://wiki.midibox.org/doku.php?id=scratchcontroller
3. Hackaday, “Building A Hard Drive Scratch Controller” (2013-08-02). Documents a DIY HDD-based scratch controller using an optical mouse sensor and MIDI. https://hackaday.com/2013/08/02/building-a-hard-drive-scratch-controller/
4. Andy Fischer, “Harddisk Turntable” (2013). Describes a HDD platter used as a manual MIDI turntable and notes limitations of sensing small/slow movement through spindle back-EMF. https://andyland.info/wordpress/harddisk-turntable/
5. STMicroelectronics, L6246 datasheet. Describes a dedicated current-controlled H-bridge driver for HDD voice-coil actuators. Included as a warning that VCMs require a proper driver; it is not part of v0.1. https://www.st.com/resource/en/datasheet/l6246.pdf
6. “FriiTriga, a triggered controller with an optical beam shutter using a hard disk drive voice-coil actuator” (2024). Describes a separate VCM actuator-control application; not a scratch-playback design. https://pmc.ncbi.nlm.nih.gov/articles/PMC11225651/

## Source classification

- Practical design precedent: Daisy turntable synth, MIDIbox scratch controller, Hackaday HDD scratch controller, Andyland harddisk turntable.
- Component engineering reference: ST L6246 datasheet.
- Adjacent actuator application: FriiTriga paper.

External references are informational. No source has been copied wholesale into this project.
