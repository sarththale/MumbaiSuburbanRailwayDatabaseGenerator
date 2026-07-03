from parsers.harbour_parser import parse_harbour_pdf
from parsers.central_parser import parse_central_pdf
from parsers.western_parser import parse_western_pdf
from parsers.transharbour_parser import parse_transharbour_pdf
from parsers.uran_parser import parse_uran_pdf


def dispatch(pdf):

    parser = pdf["parser"]

    pdf_path = pdf["file"]

    line = pdf["line"]

    direction = pdf["direction"]

    if parser == "harbour":

        return parse_harbour_pdf(
            pdf_path,
            line,
            direction
        )

    elif parser == "central":

        return parse_central_pdf(
            pdf_path,
            line,
            direction
        )

    elif parser == "western":

        return parse_western_pdf(
            pdf_path,
            line,
            direction
        )

    elif parser == "transharbour":

        return parse_transharbour_pdf(
            pdf_path,
            line,
            direction
        )

    elif parser == "uran":

        return parse_uran_pdf(
            pdf_path,
            line,
            direction
        )

    else:

        raise ValueError(
            f"Unknown parser: {parser}"
        )