"""The return as a file (JSON) in the department's own format, to check it. The portal does not take it for filing (reference/cbdt/schemas).
It needs the client's name, PAN, bank account and so on. They come with each request, from the portal's prefilled file and from what the user types.
They are used in memory, and never stored or logged. Whatever is missing is asked for by name: nothing is guessed or filled with a made-up value."""
