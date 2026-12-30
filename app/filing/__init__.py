"""The return file (JSON) for the e-filing portal, in the department's own format (reference/cbdt/schemas).
It needs the client's name, PAN, bank account and so on. They come with each request, from the portal's prefilled file and from what the user types.
They are used in memory, and never stored or logged. Whatever is missing is asked for by name: nothing is guessed or filled with a made-up value."""
