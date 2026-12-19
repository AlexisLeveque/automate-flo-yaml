# Function reference

All 104 expression functions with their signatures and a link to the official description. Call them inside expressions: `'=dateFormat(Now, "yyyy-MM-dd")'`.

[abs](#abs), [acos](#acos), [asin](#asin), [associate](#associate), [atan](#atan), [atan2](#atan2), [base64Decode](#base64decode), [base64Encode](#base64encode), [bearing](#bearing), [bigint](#bigint), [ceil](#ceil), [celsius](#celsius), [char](#char), [cliEncode](#cliencode), [clock](#clock), [coalesce](#coalesce), [colorRecode](#colorrecode), [concat](#concat), [contains](#contains), [convType](#convtype), [coordFormat](#coordformat), [copy](#copy), [cos](#cos), [crc32](#crc32), [ctz](#ctz), [date](#date), [dateFormat](#dateformat), [dateParse](#dateparse), [dateParts](#dateparts), [declination](#declination), [disjoint](#disjoint), [distance](#distance), [distinct](#distinct), [durationFormat](#durationformat), [except](#except), [exp](#exp), [extend](#extend), [fahrenheit](#fahrenheit), [fileUri](#fileuri), [filter](#filter), [findAll](#findall), [floor](#floor), [Functions](#functions), [glob](#glob), [hexDecode](#hexdecode), [hexEncode](#hexencode), [indexOf](#indexof), [intersect](#intersect), [join](#join), [jsonDecode](#jsondecode), [jsonEncode](#jsonencode), [keys](#keys), [levenshtein](#levenshtein), [localTime](#localtime), [log](#log), [lowerCase](#lowercase), [matches](#matches), [max](#max), [md5](#md5), [mimeType](#mimetype), [min](#min), [numberFormat](#numberformat), [phoneFormat](#phoneformat), [phoneq](#phoneq), [pow](#pow), [random](#random), [replaceAll](#replaceall), [reverse](#reverse), [round](#round), [runtime](#runtime), [sha1](#sha1), [sha256](#sha256), [shuffle](#shuffle), [sift](#sift), [sin](#sin), [sizeFormat](#sizeformat), [slice](#slice), [sort](#sort), [split](#split), [sqlEncode](#sqlencode), [sqrt](#sqrt), [storage](#storage), [substr](#substr), [sum](#sum), [tan](#tan), [time](#time), [timeMerge](#timemerge), [timePart](#timepart), [trim](#trim), [trunc](#trunc), [type](#type), [undead](#undead), [union](#union), [unorm](#unorm), [upperCase](#uppercase), [urlDecode](#urldecode), [urlEncode](#urlencode), [utcTime](#utctime), [uuid4](#uuid4), [values](#values), [vercmp](#vercmp), [xmlDecode](#xmldecode), [xmlEncode](#xmlencode), [xpathEncode](#xpathencode)

## abs

`numeric abs(numeric)`

Parameters: `numeric`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/abs.html)

## acos

`number acos(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/acos.html)

## asin

`number asin(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/asin.html)

## associate

`dictionary associate(keys, values)`

Parameters: `keys`, `values`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/associate.html)

## atan

`number atan(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/atan.html)

## atan2

`number atan2(y, x)`

Parameters: `x`, `y`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/atan2.html)

## base64Decode

`text base64Decode(text, flags)`

Parameters: `text`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/base64_decode.html)

## base64Encode

`text base64Encode(text, flags)`

Parameters: `text`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/base64_encode.html)

## bearing

`number bearing(lat1, lon1, lat2, lon2)`

Parameters: `lat1`, `lon1`, `lat2`, `lon2`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/bearing.html)

## bigint

`bigint bigint(value)`

Parameters: `value`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/bigint.html)

## ceil

`numeric ceil(numeric)`

Parameters: `numeric`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/ceil.html)

## celsius

`number celsius(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/celsius.html)

## char

`text char(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/char.html)

## cliEncode

`text cliEncode(text)`

Parameters: `text`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/cli_encode.html)

## clock

`text clock(type)`

Parameters: `type`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/clock.html)

## coalesce

`value coalesce(value1, value2, …, valueN)`

Parameters: `value1`, `value2`, `valueN`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/coalesce.html)

## colorRecode

`value colorRecode(color, transform, alpha)`

Parameters: `color`, `transform`, `alpha`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/color_recode.html)

## concat

`array concat(value1, value2, …, valueN)`

Parameters: `value1`, `value2`, `valueN`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/concat.html)

## contains

`number contains(container, value, flags)`

Parameters: `container`, `value`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/contains.html)

## convType

`text convType(dictionary, key)`

Parameters: `dictionary`, `key`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/conv_type.html)

## coordFormat

`text coordFormat(degree, pattern, language)`

Parameters: `degree`, `pattern`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/coord_format.html)

## copy

`value copy(value, deep)`

Parameters: `value`, `deep`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/copy.html)

## cos

`number cos(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/cos.html)

## crc32

`text crc32(text, flags)`

Parameters: `text`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/crc32.html)

## ctz

`number ctz(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/ctz.html)

## date

`number date(year,month,dayOfMonth,timeZone)`

Parameters: `year`, `month`, `dayOfMonth`, `timeZone`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/date.html)

## dateFormat

`text dateFormat(timestamp, pattern, timeZone, language)`

Parameters: `timestamp`, `pattern`, `timeZone`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/date_format.html)

## dateParse

`number dateParse(text, pattern, timeZone, language)`

Parameters: `text`, `pattern`, `timeZone`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/date_parse.html)

## dateParts

`array dateParts(timestamp, timeZone)`

Parameters: `timestamp`, `timeZone`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/date_parts.html)

## declination

`number declination(latitude, longitude, altitude, timestamp)`

Parameters: `latitude`, `longitude`, `altitude`, `timestamp`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/declination.html)

## disjoint

`container disjoint(container1, container2)`

Parameters: `container1`, `container2`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/disjoint.html)

## distance

`number distance(latitude1, longitude1, latitude2, longitude2)`

Parameters: `latitude1`, `longitude1`, `latitude2`, `longitude2`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/distance.html)

## distinct

`array distinct(array)`

Parameters: `array`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/distinct.html)

## durationFormat

`text durationFormat(duration, pattern, language)`

Parameters: `duration`, `pattern`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/duration_format.html)

## except

`container except(container1, container2)`

Parameters: `container1`, `container2`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/except.html)

## exp

`number exp(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/exp.html)

## extend

`dictionary extend(dict1, dict2, …, dictN)`

Parameters: `dict1`, `dict2`, `dictN`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/extend.html)

## fahrenheit

`number fahrenheit(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/fahrenheit.html)

## fileUri

`text fileUri(path, flags)`

Parameters: `path`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/file_uri.html)

## filter

`container filter(container, flags)`

Parameters: `container`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/filter.html)

## findAll

`array findAll(text, regex)`

Parameters: `text`, `regex`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/find_all.html)

## floor

`numeric floor(numeric)`

Parameters: `numeric`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/floor.html)

## Functions



[Full description on llamalab.com](https://llamalab.com/automate/doc/function/index.html)

## glob

`number glob(text, pattern)`

Parameters: `text`, `pattern`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/glob.html)

## hexDecode

`text hexDecode(text, charset)`

Parameters: `text`, `text`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/hex_decode.html)

## hexEncode

`text hexEncode(value, charset)`

Parameters: `value`, `text`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/hex_encode.html)

## indexOf

`number indexOf(container, value, startIndex)`

Parameters: `container`, `value`, `startIndex`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/index_of.html)

## intersect

`container intersect(container1, container2)`

Parameters: `container1`, `container2`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/intersect.html)

## join

`text join(container, delimiter)`

Parameters: `container`, `value`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/join.html)

## jsonDecode

`value jsonDecode(text)`

Parameters: `text`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/json_decode.html)

## jsonEncode

`value jsonEncode(value)`

Parameters: `value`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/json_encode.html)

## keys

`array keys(dictionary)`

Parameters: `dictionary`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/keys.html)

## levenshtein

`number levenshtein(text1, text2)`

Parameters: `text1`, `text2`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/levenshtein.html)

## localTime

`number localTime(timestamp, timeZone)`

Parameters: `timestamp`, `timeZone`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/local_time.html)

## log

`number log(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/log.html)

## lowerCase

`text lowerCase(text, language)`

Parameters: `text`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/lower_case.html)

## matches

`array matches(value, regex)`

Parameters: `value`, `regex`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/matches.html)

## max

`value max(value1, value2, …, valueN)`

Parameters: `value1`, `value2`, `valueN`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/max.html)

## md5

`text md5(text, flags)`

Parameters: `text`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/md5.html)

## mimeType

`text mimeType(filename)`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/mime_type.html)

## min

`value min(value1, value2, …, valueN)`

Parameters: `value1`, `value2`, `valueN`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/min.html)

## numberFormat

`text numberFormat(number, pattern, language)`

Parameters: `number`, `pattern`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/number_format.html)

## phoneFormat

`text phoneFormat(phone, standard, country)`

Parameters: `phone`, `standard`, `country`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/phone_format.html)

## phoneq

`number phoneq(phone1, phone2)`

Parameters: `phone1`, `phone2`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/phone_equal.html)

## pow

`numeric pow(base, exponent)`

Parameters: `base`, `exponent`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/pow.html)

## random

`numeric random(bound)`

Parameters: `bound`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/random.html)

## replaceAll

`text replaceAll(text, regex, replacement)`

Parameters: `text`, `regex`, `replacement`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/replace_all.html)

## reverse

`value reverse(value)`

Parameters: `value`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/reverse.html)

## round

`numeric round(numeric)`

Parameters: `numeric`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/round.html)

## runtime

`value runtime(name)`

Parameters: `name`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/runtime.html)

## sha1

`text sha1(text, flags)`

Parameters: `text`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/sha1.html)

## sha256

`text sha256(text, flags)`

Parameters: `text`, `flags`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/sha256.html)

## shuffle

`array shuffle(array)`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/shuffle.html)

## sift

`container sift(container, selection)`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/sift.html)

## sin

`number sin(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/sin.html)

## sizeFormat

`text sizeFormat(size, pattern, language)`

Parameters: `size`, `pattern`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/size_format.html)

## slice

`container slice(container, startIndex, endIndex)`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/slice.html)

## sort

`array sort(array, flags, language)`

Parameters: `array`, `flags`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/sort.html)

## split

`array split(text, regex)`

Parameters: `text`, `regex`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/split.html)

## sqlEncode

`text sqlEncode(value)`

Parameters: `text`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/sql_encode.html)

## sqrt

`numeric sqrt(value)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/sqrt.html)

## storage

`text storage(type, path)`

Parameters: `type`, `path`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/storage.html)

## substr

`text substr(text, index, length)`

Parameters: `text`, `index`, `length`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/substr.html)

## sum

`number sum(container)`

Parameters: `container`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/sum.html)

## tan

`number tan(number)`

Parameters: `number`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/tan.html)

## time

`number time(hours, minutes, seconds, milliseconds)`

Parameters: `hours`, `minutes`, `seconds`, `milliseconds`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/time.html)

## timeMerge

`number timeMerge(timestamp, timeOfDay, timeZone)`

Parameters: `timestamp`, `timeOfDay`, `timeZone`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/time_merge.html)

## timePart

`number timePart(timestamp, timeZone)`

Parameters: `timestamp`, `timeZone`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/time_part.html)

## trim

`text trim(text)`

Parameters: `text`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/trim.html)

## trunc

`numeric trunc(numeric)`

Parameters: `numeric`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/trunc.html)

## type

`text type(value)`

Parameters: `value`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/type.html)

## undead

`number undead(dead, basic)`

Parameters: `dead`, `basic`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/undead.html)

## union

`container union(container1, container2, …, containerN)`

Parameters: `container1`, `container2`, `containerN`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/union.html)

## unorm

`text unorm(text, form)`

Parameters: `text`, `form`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/unorm.html)

## upperCase

`text upperCase(text, language)`

Parameters: `text`, `language`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/upper_case.html)

## urlDecode

`value urlDecode(text, flags, charset)`

Parameters: `text`, `flags`, `charset`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/url_decode.html)

## urlEncode

`text urlEncode(value, charset)`

Parameters: `value`, `charset`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/url_encode.html)

## utcTime

`number utcTime(timestamp, timeZone)`

Parameters: `timestamp`, `timeZone`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/utc_time.html)

## uuid4

`text uuid4()`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/uuid4.html)

## values

`array values(dictionary)`

Parameters: `dictionary`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/values.html)

## vercmp

`number vercmp(text1, text2)`

Parameters: `text1`, `text2`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/version_compare.html)

## xmlDecode

`value xmlDecode(text, flags, namespaces)`

Parameters: `text`, `flags`, `namespaces`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/xml_decode.html)

## xmlEncode

`text xmlEncode(value, flags, namespaces)`

Parameters: `value`, `flags`, `namespaces`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/xml_encode.html)

## xpathEncode

`text xpathEncode(text)`

Parameters: `text`

[Full description on llamalab.com](https://llamalab.com/automate/doc/function/xpath_encode.html)
