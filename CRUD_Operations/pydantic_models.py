from pydantic import BaseModel, Field

class CrimeCreate(BaseModel):
    id: int
    case_number: str = Field(min_length=1)
    date: str | None = None
    block: str
    iucr_code: str

    arrest: bool
    domestic: bool

    beat_num: int
    district_code: int
    ward_no: int
    community_code: int

    fbi_code: str

    location_desc: str | None = None
    x_coordinate: float | None = None
    y_coordinate: float | None = None
    date_of_update: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    location: str | None = None


class CrimeUpdate(BaseModel):
    date: str | None = None
    block: str | None = None
    iucr_code: str | None = None

    arrest: bool | None = None
    domestic: bool | None = None

    beat_num: int | None = None
    district_code: int | None = None
    ward_no: int | None = None
    community_code: int | None = None

    fbi_code: str | None = None

    location_desc: str | None = None
    x_coordinate: float | None = None
    y_coordinate: float | None = None
    date_of_update: str | None = None
    latitude: float | None = None
    longitude: float | None = None
    location: str | None = None