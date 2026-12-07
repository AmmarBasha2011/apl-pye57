"""مولّد تلقائياً — مكتبة pye57 لـ APL.

مكتبة pye57 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pye57، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYE57_FUNCS = {
    "بي_57_استثناء_بي_E_57_استثناء": "pye57.exception.PyE57Exception",
    "بي_57_سكان_هيدير_سكان_هيدير": "pye57.scan_header.ScanHeader",
    "بي_57_سكان_هيدير_سكان_هيدير_بريتي_برينت": "pye57.scan_header.ScanHeader.pretty_print",
    "بي_57_سكان_هيدير_سكان_هيدير_جلب_كوردينات_سيستيم": "pye57.scan_header.ScanHeader.get_coordinate_system",
    "بي_57_سكان_هيدير_سكان_هيدير_فروم_بيانات_3_د": "pye57.scan_header.ScanHeader.from_data3d",
    "بي_57_سكان_هيدير_سكان_هيدير_يملك_بوس": "pye57.scan_header.ScanHeader.has_pose",
    "بي_57_ليب_57_E_57_استثناء": "pye57.libe57.E57Exception",
    "بي_57_ليب_57_بلوب_نود": "pye57.libe57.BlobNode",
    "بي_57_ليب_57_بلوب_نود_اقرأ": "pye57.libe57.BlobNode.read",
    "بي_57_ليب_57_بلوب_نود_اقرأ_بوفير": "pye57.libe57.BlobNode.read_buffer",
    "بي_57_ليب_57_بلوب_نود_اكتب": "pye57.libe57.BlobNode.write",
    "بي_57_ليب_57_بلوب_نود_بارينت": "pye57.libe57.BlobNode.parent",
    "بي_57_ليب_57_بلوب_نود_بيت_عدد": "pye57.libe57.BlobNode.byteCount",
    "بي_57_ليب_57_بلوب_نود_تشيك_ينفاريانت": "pye57.libe57.BlobNode.checkInvariant",
    "بي_57_ليب_57_بلوب_نود_ديست_يماج_ملف": "pye57.libe57.BlobNode.destImageFile",
    "بي_57_ليب_57_بلوب_نود_مسار_اسم": "pye57.libe57.BlobNode.pathName",
    "بي_57_ليب_57_بلوب_نود_هل_اتاتشيد": "pye57.libe57.BlobNode.isAttached",
    "بي_57_ليب_57_بلوب_نود_هل_روت": "pye57.libe57.BlobNode.isRoot",
    "بي_57_ليب_57_بلوب_نود_يليمينت_اسم": "pye57.libe57.BlobNode.elementName",
    "بي_57_ليب_57_خطأ_كود": "pye57.libe57.ErrorCode",
    "بي_57_ليب_57_ساورك_ديست_بوفير": "pye57.libe57.SourceDestBuffer",
    "بي_57_ليب_57_ساورك_ديست_بوفير_تشيك_ينفاريانت": "pye57.libe57.SourceDestBuffer.checkInvariant",
    "بي_57_ليب_57_ساورك_ديست_بوفير_دو_سكالينج": "pye57.libe57.SourceDestBuffer.doScaling",
    "بي_57_ليب_57_ساورك_ديست_بوفير_دو_كونفيرسيون": "pye57.libe57.SourceDestBuffer.doConversion",
    "بي_57_ليب_57_ساورك_ديست_بوفير_ستريد": "pye57.libe57.SourceDestBuffer.stride",
    "بي_57_ليب_57_ساورك_ديست_بوفير_كاباسيتي": "pye57.libe57.SourceDestBuffer.capacity",
    "بي_57_ليب_57_ساورك_ديست_بوفير_مسار_اسم": "pye57.libe57.SourceDestBuffer.pathName",
    "بي_57_ليب_57_ستروكتور_نود": "pye57.libe57.StructureNode",
    "بي_57_ليب_57_ستروكتور_نود_بارينت": "pye57.libe57.StructureNode.parent",
    "بي_57_ليب_57_ستروكتور_نود_تشيك_ينفاريانت": "pye57.libe57.StructureNode.checkInvariant",
    "بي_57_ليب_57_ستروكتور_نود_تشيلد_عدد": "pye57.libe57.StructureNode.childCount",
    "بي_57_ليب_57_ستروكتور_نود_جلب": "pye57.libe57.StructureNode.get",
    "بي_57_ليب_57_ستروكتور_نود_ديست_يماج_ملف": "pye57.libe57.StructureNode.destImageFile",
    "بي_57_ليب_57_ستروكتور_نود_ضبط": "pye57.libe57.StructureNode.set",
    "بي_57_ليب_57_ستروكتور_نود_مسار_اسم": "pye57.libe57.StructureNode.pathName",
    "بي_57_ليب_57_ستروكتور_نود_هل_اتاتشيد": "pye57.libe57.StructureNode.isAttached",
    "بي_57_ليب_57_ستروكتور_نود_هل_ديفينيد": "pye57.libe57.StructureNode.isDefined",
    "بي_57_ليب_57_ستروكتور_نود_هل_روت": "pye57.libe57.StructureNode.isRoot",
    "بي_57_ليب_57_ستروكتور_نود_يليمينت_اسم": "pye57.libe57.StructureNode.elementName",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود": "pye57.libe57.ScaledIntegerNode",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_بارينت": "pye57.libe57.ScaledIntegerNode.parent",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_تشيك_ينفاريانت": "pye57.libe57.ScaledIntegerNode.checkInvariant",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_ديست_يماج_ملف": "pye57.libe57.ScaledIntegerNode.destImageFile",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_راو_قيمة": "pye57.libe57.ScaledIntegerNode.rawValue",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_سكال": "pye57.libe57.ScaledIntegerNode.scale",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_سكاليد_قيمة": "pye57.libe57.ScaledIntegerNode.scaledValue",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_سكاليد_ماكسيموم": "pye57.libe57.ScaledIntegerNode.scaledMaximum",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_سكاليد_مينيموم": "pye57.libe57.ScaledIntegerNode.scaledMinimum",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_ماكسيموم": "pye57.libe57.ScaledIntegerNode.maximum",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_مسار_اسم": "pye57.libe57.ScaledIntegerNode.pathName",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_مينيموم": "pye57.libe57.ScaledIntegerNode.minimum",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_هل_اتاتشيد": "pye57.libe57.ScaledIntegerNode.isAttached",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_هل_روت": "pye57.libe57.ScaledIntegerNode.isRoot",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_وفسيت": "pye57.libe57.ScaledIntegerNode.offset",
    "بي_57_ليب_57_سكاليد_ينتيجير_نود_يليمينت_اسم": "pye57.libe57.ScaledIntegerNode.elementName",
    "بي_57_ليب_57_عشري_بريسيسيون": "pye57.libe57.FloatPrecision",
    "بي_57_ليب_57_عشري_نود": "pye57.libe57.FloatNode",
    "بي_57_ليب_57_عشري_نود_بارينت": "pye57.libe57.FloatNode.parent",
    "بي_57_ليب_57_عشري_نود_بريسيسيون": "pye57.libe57.FloatNode.precision",
    "بي_57_ليب_57_عشري_نود_تشيك_ينفاريانت": "pye57.libe57.FloatNode.checkInvariant",
    "بي_57_ليب_57_عشري_نود_ديست_يماج_ملف": "pye57.libe57.FloatNode.destImageFile",
    "بي_57_ليب_57_عشري_نود_قيمة": "pye57.libe57.FloatNode.value",
    "بي_57_ليب_57_عشري_نود_ماكسيموم": "pye57.libe57.FloatNode.maximum",
    "بي_57_ليب_57_عشري_نود_مسار_اسم": "pye57.libe57.FloatNode.pathName",
    "بي_57_ليب_57_عشري_نود_مينيموم": "pye57.libe57.FloatNode.minimum",
    "بي_57_ليب_57_عشري_نود_هل_اتاتشيد": "pye57.libe57.FloatNode.isAttached",
    "بي_57_ليب_57_عشري_نود_هل_روت": "pye57.libe57.FloatNode.isRoot",
    "بي_57_ليب_57_عشري_نود_يليمينت_اسم": "pye57.libe57.FloatNode.elementName",
    "بي_57_ليب_57_فيكتور_ساورك_ديست_بوفير": "pye57.libe57.VectorSourceDestBuffer",
    "بي_57_ليب_57_فيكتور_ساورك_ديست_بوفير_أدرج": "pye57.libe57.VectorSourceDestBuffer.insert",
    "بي_57_ليب_57_فيكتور_ساورك_ديست_بوفير_ألحق": "pye57.libe57.VectorSourceDestBuffer.append",
    "بي_57_ليب_57_فيكتور_ساورك_ديست_بوفير_اسحب": "pye57.libe57.VectorSourceDestBuffer.pop",
    "بي_57_ليب_57_فيكتور_ساورك_ديست_بوفير_امسح": "pye57.libe57.VectorSourceDestBuffer.clear",
    "بي_57_ليب_57_فيكتور_ساورك_ديست_بوفير_مدّد": "pye57.libe57.VectorSourceDestBuffer.extend",
    "بي_57_ليب_57_فيكتور_نود": "pye57.libe57.VectorNode",
    "بي_57_ليب_57_فيكتور_نود_ألحق": "pye57.libe57.VectorNode.append",
    "بي_57_ليب_57_فيكتور_نود_الو_هيتيرو_تشيلدرين": "pye57.libe57.VectorNode.allowHeteroChildren",
    "بي_57_ليب_57_فيكتور_نود_بارينت": "pye57.libe57.VectorNode.parent",
    "بي_57_ليب_57_فيكتور_نود_تشيك_ينفاريانت": "pye57.libe57.VectorNode.checkInvariant",
    "بي_57_ليب_57_فيكتور_نود_تشيلد_عدد": "pye57.libe57.VectorNode.childCount",
    "بي_57_ليب_57_فيكتور_نود_جلب": "pye57.libe57.VectorNode.get",
    "بي_57_ليب_57_فيكتور_نود_ديست_يماج_ملف": "pye57.libe57.VectorNode.destImageFile",
    "بي_57_ليب_57_فيكتور_نود_مسار_اسم": "pye57.libe57.VectorNode.pathName",
    "بي_57_ليب_57_فيكتور_نود_هل_اتاتشيد": "pye57.libe57.VectorNode.isAttached",
    "بي_57_ليب_57_فيكتور_نود_هل_ديفينيد": "pye57.libe57.VectorNode.isDefined",
    "بي_57_ليب_57_فيكتور_نود_هل_روت": "pye57.libe57.VectorNode.isRoot",
    "بي_57_ليب_57_فيكتور_نود_يليمينت_اسم": "pye57.libe57.VectorNode.elementName",
    "بي_57_ليب_57_كومبريسيد_فيكتور_ريدير": "pye57.libe57.CompressedVectorReader",
    "بي_57_ليب_57_كومبريسيد_فيكتور_ريدير_أغلق": "pye57.libe57.CompressedVectorReader.close",
    "بي_57_ليب_57_كومبريسيد_فيكتور_ريدير_ابحث": "pye57.libe57.CompressedVectorReader.seek",
    "بي_57_ليب_57_كومبريسيد_فيكتور_ريدير_اقرأ": "pye57.libe57.CompressedVectorReader.read",
    "بي_57_ليب_57_كومبريسيد_فيكتور_ريدير_تشيك_ينفاريانت": "pye57.libe57.CompressedVectorReader.checkInvariant",
    "بي_57_ليب_57_كومبريسيد_فيكتور_ريدير_كومبريسيد_فيكتور_نود": "pye57.libe57.CompressedVectorReader.compressedVectorNode",
    "بي_57_ليب_57_كومبريسيد_فيكتور_ريدير_هل_افتح": "pye57.libe57.CompressedVectorReader.isOpen",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود": "pye57.libe57.CompressedVectorNode",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_بارينت": "pye57.libe57.CompressedVectorNode.parent",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_بروتوتيب": "pye57.libe57.CompressedVectorNode.prototype",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_تشيك_ينفاريانت": "pye57.libe57.CompressedVectorNode.checkInvariant",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_تشيلد_عدد": "pye57.libe57.CompressedVectorNode.childCount",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_ديست_يماج_ملف": "pye57.libe57.CompressedVectorNode.destImageFile",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_ريدير": "pye57.libe57.CompressedVectorNode.reader",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_كوديكس": "pye57.libe57.CompressedVectorNode.codecs",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_مسار_اسم": "pye57.libe57.CompressedVectorNode.pathName",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_هل_اتاتشيد": "pye57.libe57.CompressedVectorNode.isAttached",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_هل_روت": "pye57.libe57.CompressedVectorNode.isRoot",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_وريتير": "pye57.libe57.CompressedVectorNode.writer",
    "بي_57_ليب_57_كومبريسيد_فيكتور_نود_يليمينت_اسم": "pye57.libe57.CompressedVectorNode.elementName",
    "بي_57_ليب_57_كومبريسيد_فيكتور_وريتير": "pye57.libe57.CompressedVectorWriter",
    "بي_57_ليب_57_كومبريسيد_فيكتور_وريتير_أغلق": "pye57.libe57.CompressedVectorWriter.close",
    "بي_57_ليب_57_كومبريسيد_فيكتور_وريتير_اكتب": "pye57.libe57.CompressedVectorWriter.write",
    "بي_57_ليب_57_كومبريسيد_فيكتور_وريتير_تشيك_ينفاريانت": "pye57.libe57.CompressedVectorWriter.checkInvariant",
    "بي_57_ليب_57_كومبريسيد_فيكتور_وريتير_كومبريسيد_فيكتور_نود": "pye57.libe57.CompressedVectorWriter.compressedVectorNode",
    "بي_57_ليب_57_كومبريسيد_فيكتور_وريتير_هل_افتح": "pye57.libe57.CompressedVectorWriter.isOpen",
    "بي_57_ليب_57_ميموري_ريبريسينتاتيون": "pye57.libe57.MemoryRepresentation",
    "بي_57_ليب_57_نص_نود": "pye57.libe57.StringNode",
    "بي_57_ليب_57_نص_نود_بارينت": "pye57.libe57.StringNode.parent",
    "بي_57_ليب_57_نص_نود_تشيك_ينفاريانت": "pye57.libe57.StringNode.checkInvariant",
    "بي_57_ليب_57_نص_نود_ديست_يماج_ملف": "pye57.libe57.StringNode.destImageFile",
    "بي_57_ليب_57_نص_نود_قيمة": "pye57.libe57.StringNode.value",
    "بي_57_ليب_57_نص_نود_مسار_اسم": "pye57.libe57.StringNode.pathName",
    "بي_57_ليب_57_نص_نود_هل_اتاتشيد": "pye57.libe57.StringNode.isAttached",
    "بي_57_ليب_57_نص_نود_هل_روت": "pye57.libe57.StringNode.isRoot",
    "بي_57_ليب_57_نص_نود_يليمينت_اسم": "pye57.libe57.StringNode.elementName",
    "بي_57_ليب_57_نود": "pye57.libe57.Node",
    "بي_57_ليب_57_نود_بارينت": "pye57.libe57.Node.parent",
    "بي_57_ليب_57_نود_تشيك_ينفاريانت": "pye57.libe57.Node.checkInvariant",
    "بي_57_ليب_57_نود_ديست_يماج_ملف": "pye57.libe57.Node.destImageFile",
    "بي_57_ليب_57_نود_مسار_اسم": "pye57.libe57.Node.pathName",
    "بي_57_ليب_57_نود_نوع": "pye57.libe57.Node.type",
    "بي_57_ليب_57_نود_نوع_2": "pye57.libe57.NodeType",
    "بي_57_ليب_57_نود_هل_اتاتشيد": "pye57.libe57.Node.isAttached",
    "بي_57_ليب_57_نود_هل_روت": "pye57.libe57.Node.isRoot",
    "بي_57_ليب_57_نود_يليمينت_اسم": "pye57.libe57.Node.elementName",
    "بي_57_ليب_57_يماج_ملف": "pye57.libe57.ImageFile",
    "بي_57_ليب_57_يماج_ملف_أغلق": "pye57.libe57.ImageFile.close",
    "بي_57_ليب_57_يماج_ملف_تشيك_ينفاريانت": "pye57.libe57.ImageFile.checkInvariant",
    "بي_57_ليب_57_يماج_ملف_روت": "pye57.libe57.ImageFile.root",
    "بي_57_ليب_57_يماج_ملف_ريدير_عدد": "pye57.libe57.ImageFile.readerCount",
    "بي_57_ليب_57_يماج_ملف_كانسيل": "pye57.libe57.ImageFile.cancel",
    "بي_57_ليب_57_يماج_ملف_ملف_اسم": "pye57.libe57.ImageFile.fileName",
    "بي_57_ليب_57_يماج_ملف_هل_افتح": "pye57.libe57.ImageFile.isOpen",
    "بي_57_ليب_57_يماج_ملف_هل_وريتابل": "pye57.libe57.ImageFile.isWritable",
    "بي_57_ليب_57_يماج_ملف_هل_يليمينت_اسم_يكستينديد": "pye57.libe57.ImageFile.isElementNameExtended",
    "بي_57_ليب_57_يماج_ملف_وريتير_عدد": "pye57.libe57.ImageFile.writerCount",
    "بي_57_ليب_57_يماج_ملف_يكستينسيونس_أضف": "pye57.libe57.ImageFile.extensionsAdd",
    "بي_57_ليب_57_يماج_ملف_يكستينسيونس_بريفيكس": "pye57.libe57.ImageFile.extensionsPrefix",
    "بي_57_ليب_57_يماج_ملف_يكستينسيونس_عدد": "pye57.libe57.ImageFile.extensionsCount",
    "بي_57_ليب_57_يماج_ملف_يكستينسيونس_لوكوب_بريفيكس": "pye57.libe57.ImageFile.extensionsLookupPrefix",
    "بي_57_ليب_57_يماج_ملف_يكستينسيونس_لوكوب_وري": "pye57.libe57.ImageFile.extensionsLookupUri",
    "بي_57_ليب_57_يماج_ملف_يكستينسيونس_وري": "pye57.libe57.ImageFile.extensionsUri",
    "بي_57_ليب_57_يماج_ملف_يليمينت_اسم_بارس": "pye57.libe57.ImageFile.elementNameParse",
    "بي_57_ليب_57_ينتيجير_نود": "pye57.libe57.IntegerNode",
    "بي_57_ليب_57_ينتيجير_نود_بارينت": "pye57.libe57.IntegerNode.parent",
    "بي_57_ليب_57_ينتيجير_نود_تشيك_ينفاريانت": "pye57.libe57.IntegerNode.checkInvariant",
    "بي_57_ليب_57_ينتيجير_نود_ديست_يماج_ملف": "pye57.libe57.IntegerNode.destImageFile",
    "بي_57_ليب_57_ينتيجير_نود_قيمة": "pye57.libe57.IntegerNode.value",
    "بي_57_ليب_57_ينتيجير_نود_ماكسيموم": "pye57.libe57.IntegerNode.maximum",
    "بي_57_ليب_57_ينتيجير_نود_مسار_اسم": "pye57.libe57.IntegerNode.pathName",
    "بي_57_ليب_57_ينتيجير_نود_مينيموم": "pye57.libe57.IntegerNode.minimum",
    "بي_57_ليب_57_ينتيجير_نود_هل_اتاتشيد": "pye57.libe57.IntegerNode.isAttached",
    "بي_57_ليب_57_ينتيجير_نود_هل_روت": "pye57.libe57.IntegerNode.isRoot",
    "بي_57_ليب_57_ينتيجير_نود_يليمينت_اسم": "pye57.libe57.IntegerNode.elementName",
    "بي_57_وتيلس_انسخ_نود": "pye57.utils.copy_node",
    "بي_57_وتيلس_جلب_فيلدس": "pye57.utils.get_fields",
    "بي_57_وتيلس_جلب_نود": "pye57.utils.get_node",
    "بي_57_وتيلس_كونفيرت_سفيريكال_إلى_كارتيسيان": "pye57.utils.convert_spherical_to_cartesian",
    "بي_57_ي_57_E57": "pye57.e57.E57",
    "بي_57_ي_57_E57_أغلق": "pye57.e57.E57.close",
    "بي_57_ي_57_E57_إلى_جلوبال": "pye57.e57.E57.to_global",
    "بي_57_ي_57_E57_اقرأ_سكان": "pye57.e57.E57.read_scan",
    "بي_57_ي_57_E57_اقرأ_سكان_راو": "pye57.e57.E57.read_scan_raw",
    "بي_57_ي_57_E57_اكتب_افتراضي_هيدير": "pye57.e57.E57.write_default_header",
    "بي_57_ي_57_E57_اكتب_سكان_راو": "pye57.e57.E57.write_scan_raw",
    "بي_57_ي_57_E57_جلب_هيدير": "pye57.e57.E57.get_header",
    "بي_57_ي_57_E57_سكان_بوسيتيون": "pye57.e57.E57.scan_position",
    "بي_57_ي_57_E57_ماك_بوفير": "pye57.e57.E57.make_buffer",
    "بي_57_ي_57_E57_ماك_بوفيرس": "pye57.e57.E57.make_buffers",
    "بي_57_ي_57_كوردينات_سيستيمس": "pye57.e57.COORDINATE_SYSTEMS",
    "بي_57_ي_57_نوافذ_خطأ": "pye57.e57.WindowsError",
}

PYE57_CONSTS = {
    "بي_57_ليب_57_E57_FLOAT_MAX": "pye57.libe57.E57_FLOAT_MAX",
    "بي_57_ليب_57_E57_FLOAT_MIN": "pye57.libe57.E57_FLOAT_MIN",
    "بي_57_ليب_57_E57_INT16_MAX": "pye57.libe57.E57_INT16_MAX",
    "بي_57_ليب_57_E57_INT16_MIN": "pye57.libe57.E57_INT16_MIN",
    "بي_57_ليب_57_E57_INT32_MAX": "pye57.libe57.E57_INT32_MAX",
    "بي_57_ليب_57_E57_INT32_MIN": "pye57.libe57.E57_INT32_MIN",
    "بي_57_ليب_57_E57_INT64_MAX": "pye57.libe57.E57_INT64_MAX",
    "بي_57_ليب_57_E57_INT64_MIN": "pye57.libe57.E57_INT64_MIN",
    "بي_57_ليب_57_E57_INT8_MAX": "pye57.libe57.E57_INT8_MAX",
    "بي_57_ليب_57_E57_INT8_MIN": "pye57.libe57.E57_INT8_MIN",
    "بي_57_ليب_57_E57_UINT8_MAX": "pye57.libe57.E57_UINT8_MAX",
    "بي_57_ليب_57_E57_UINT8_MIN": "pye57.libe57.E57_UINT8_MIN",
    "بي_57_ليب_57_E57_V1_0_URI": "pye57.libe57.E57_V1_0_URI",
    "بي_57_ليب_57_E57_داوبل_MAX": "pye57.libe57.E57_DOUBLE_MAX",
    "بي_57_ليب_57_E57_داوبل_MIN": "pye57.libe57.E57_DOUBLE_MIN",
    "بي_57_ليب_57_E57_فورمات_MAJOR": "pye57.libe57.E57_FORMAT_MAJOR",
    "بي_57_ليب_57_E57_فورمات_MINOR": "pye57.libe57.E57_FORMAT_MINOR",
    "بي_57_ليب_57_E57_ليبراري_ID": "pye57.libe57.E57_LIBRARY_ID",
    "بي_57_ليب_57_E57_وينت16_MAX": "pye57.libe57.E57_UINT16_MAX",
    "بي_57_ليب_57_E57_وينت16_MIN": "pye57.libe57.E57_UINT16_MIN",
    "بي_57_ليب_57_E57_وينت32_MAX": "pye57.libe57.E57_UINT32_MAX",
    "بي_57_ليب_57_E57_وينت32_MIN": "pye57.libe57.E57_UINT32_MIN",
    "بي_57_ليب_57_E57_وينت64_MAX": "pye57.libe57.E57_UINT64_MAX",
    "بي_57_ليب_57_E57_وينت64_MIN": "pye57.libe57.E57_UINT64_MIN",
    "بي_57_ليب_57_تشيكسوم_بوليسي_ALL": "pye57.libe57.CHECKSUM_POLICY_ALL",
    "بي_57_ليب_57_تشيكسوم_بوليسي_HALF": "pye57.libe57.CHECKSUM_POLICY_HALF",
    "بي_57_ليب_57_تشيكسوم_بوليسي_NONE": "pye57.libe57.CHECKSUM_POLICY_NONE",
    "بي_57_ليب_57_تشيكسوم_بوليسي_سبارس": "pye57.libe57.CHECKSUM_POLICY_SPARSE",
}

IMPORT_MODULES = ['pye57', 'pye57.e57', 'pye57.exception', 'pye57.libe57', 'pye57.scan_header', 'pye57.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pye57)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYE57_HELP = [
    "# pye57 - مكتبة pye57 للغة APL",
]

_PYE57_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pye57_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYE57_CONSTS:
        return PYE57_CONSTS[word]
    if word in PYE57_FUNCS:
        return PYE57_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYE57_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYE57_TOKEN.sub(_pye57_replace, text)
