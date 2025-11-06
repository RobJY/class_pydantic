from pydantic import BaseModel, ConfigDict, Field, field_serializer, ValidationError
from datetime import date
from pprint import pprint
from enum import Enum
from pydantic.alias_generators import to_camel

class AutomobileType(Enum):
    sedan = "Sedan"
    coupe = "Coupe"
    convertible = "Convertible"
    suv = "SUV"
    truck = "Truck"

class Automobile(BaseModel):
    model_config = ConfigDict(
        extra='forbid', 
        str_strip_whitespace=True,
        validate_assignment=True,
        validate_default=True,
        populate_by_name=True,
        alias_generator=to_camel)

    manufacturer: str                            
    series_name: str                             
    type_: AutomobileType = Field(alias="type")
    is_electric: bool = False                    
    manufactured_date: date = Field(validation_alias="completionDate")
    base_msrp_usd: float = Field(
        validation_alias="msrpUSD",
        serialization_alias='baseMSRPUSD'
    )
    number_of_doors: int = Field(default=4, alias="doors")
    registration_country: str | None = None      
    license_plate: str | None = None
    vin: str      

    @field_serializer("manufactured_date", when_used="json-unless-none")
    def serialize_date(self, value: date) -> str:
        return value.strftime('%Y/%m/%d')

## 1 & 2 test (will fail now)

#data = {
#    "manufacturer": "BMW",
#    "series_name": "M4",
#    "type_": "Convertible",
#    "is_electric": False,
#    "manufactured_date": "2023-01-01",
#    "base_msrp_usd": 93_300,
#    "vin": "1234567890",
#    "number_of_doors": 2,
#    "registration_country": "France",
#    "license_plate": "AAA-BBB",
#}
#
#try:
#    a1 = Automobile.model_validate(data)
#except ValidationError as err:
#    print(err)
#pprint(a1)
#
#data_expected_serialization = {
#    'manufacturer': 'BMW',
#    'series_name': 'M4',
#    'type_': 'Convertible',
#    'is_electric': False,
#    'manufactured_date': date(2023,1,1),
#    'base_msrp_usd': 93_300,
#    'vin': '1234567890',
#    'number_of_doors': 2,
#    'registration_country': 'France',
#    'license_plate': 'AAA-BBB',
#}
#
## JSON
#data_json = '''
#{
#    "manufacturer": "BMW",
#    "series_name": "M4",
#    "type_": "Convertible",
#    "manufactured_date": "2023-01-01",
#    "base_msrp_usd": 93300,
#    "vin": "1234567890"
#}
#'''
#
#try:
#    a2 = Automobile.model_validate_json(data_json)
#except ValidationError as err:
#    print(err)
#pprint(a2)
#
#data_json_expected_serialization = {
#    'manufacturer': 'BMW',
#    'series_name': 'M4',
#    'type_': 'Convertible',
#    'is_electric': False,
#    'manufactured_date': date(2023, 1, 1),
#    'base_msrp_usd': 93_300,
#    'vin': '1234567890',
#    'number_of_doors': 4,
#    'registration_country': None,
#    'license_plate': None,
#}
#
#assert a1.model_dump() == data_expected_serialization
#assert a2.model_dump() == data_json_expected_serialization

## Project 3 tests

#data_json = '''
#{
#    "manufacturer": " BMW ",
#    "series_name": " M4 ",
#    "type_": "Convertible",
#    "manufactured_date": "2023-01-01",
#    "base_msrp_usd": 93300,
#    "vin": " 1234567890 "
#}
#'''
#
#data_json_expected_serialization = {
#    'manufacturer': 'BMW',
#    'series_name': 'M4',
#    'type_': AutomobileType.convertible,
#    'is_electric': False,
#    'manufactured_date': date(2023, 1, 1),
#    'base_msrp_usd': 93300.0,
#    'vin': '1234567890',
#    'number_of_doors': 4,
#    'registration_country': None,
#    'license_plate': None
#}


## Section 4 project

data_json = '''
{
    "manufacturer": "BMW",
    "seriesName": "M4",
    "type": "Convertible",
    "isElectric": false,
    "completionDate": "2023-01-01",
    "msrpUSD": 93300,
    "vin": "1234567890",
    "doors": 2,
    "registrationCountry": "France",
    "licensePlate": "AAA-BBB"
}
'''

expected_serialized_dict = {
    'manufacturer': 'BMW',
    'series_name': 'M4',
    'type_': AutomobileType.convertible,
    'is_electric': False,
    'manufactured_date': date(2023, 1, 1),
    'base_msrp_usd': 93300.0,
    'vin': '1234567890',
    'number_of_doors': 2,
    'registration_country': 'France',
    'license_plate': 'AAA-BBB'
}

car = Automobile.model_validate_json(data_json)

pprint(car.model_dump())

pprint(expected_serialized_dict)
