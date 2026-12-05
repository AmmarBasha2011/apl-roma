"""مولّد تلقائياً — مكتبة roma لـ APL.

مكتبة roma للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية roma، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROMA_FUNCS = {
    "روما_ترانسفورمس_افين": "roma.transforms.Affine",
    "روما_ترانسفورمس_روتاتيون": "roma.transforms.Rotation",
    "روما_ترانسفورمس_روتاتيون_لينير_نورماليز": "roma.transforms.Rotation.linear_normalize",
    "روما_ترانسفورمس_روتاتيون_ونيت_كوات": "roma.transforms.RotationUnitQuat",
    "روما_ترانسفورمس_روتاتيون_ونيت_كوات_لينير_ابلي": "roma.transforms.RotationUnitQuat.linear_apply",
    "روما_ترانسفورمس_روتاتيون_ونيت_كوات_لينير_كومبوس": "roma.transforms.RotationUnitQuat.linear_compose",
    "روما_ترانسفورمس_روتاتيون_ونيت_كوات_لينير_نورماليز": "roma.transforms.RotationUnitQuat.linear_normalize",
    "روما_ترانسفورمس_روتاتيون_ونيت_كوات_لينير_ينفيرس": "roma.transforms.RotationUnitQuat.linear_inverse",
    "روما_ترانسفورمس_ريجيد": "roma.transforms.Rigid",
    "روما_ترانسفورمس_ريجيد_إلى_ريجيدونيتكوات": "roma.transforms.Rigid.to_rigidunitquat",
    "روما_ترانسفورمس_ريجيد_ونيت_كوات": "roma.transforms.RigidUnitQuat",
    "روما_ترانسفورمس_ريجيد_ونيت_كوات_إلى_ريجيد": "roma.transforms.RigidUnitQuat.to_rigid",
    "روما_ترانسفورمس_ريجيد_ونيت_كوات_إلى_هوموجينياوس": "roma.transforms.RigidUnitQuat.to_homogeneous",
    "روما_ترانسفورمس_ريجيد_ونيت_كوات_فروم_هوموجينياوس": "roma.transforms.RigidUnitQuat.from_homogeneous",
    "روما_ترانسفورمس_لينير": "roma.transforms.Linear",
    "روما_ترانسفورمس_لينير_ابلي": "roma.transforms.Linear.apply",
    "روما_ترانسفورمس_لينير_كلون": "roma.transforms.Linear.clone",
    "روما_ترانسفورمس_لينير_كومبوس": "roma.transforms.Linear.compose",
    "روما_ترانسفورمس_لينير_لينير_ابلي": "roma.transforms.Linear.linear_apply",
    "روما_ترانسفورمس_لينير_لينير_كومبوس": "roma.transforms.Linear.linear_compose",
    "روما_ترانسفورمس_لينير_لينير_نورماليز": "roma.transforms.Linear.linear_normalize",
    "روما_ترانسفورمس_لينير_لينير_ينفيرس": "roma.transforms.Linear.linear_inverse",
    "روما_ترانسفورمس_لينير_نورماليز": "roma.transforms.Linear.normalize",
    "روما_ترانسفورمس_لينير_ينفيرس": "roma.transforms.Linear.inverse",
    "روما_ترانسفورمس_ورثونورمال": "roma.transforms.Orthonormal",
    "روما_ترانسفورمس_ورثونورمال_لينير_نورماليز": "roma.transforms.Orthonormal.linear_normalize",
    "روما_ترانسفورمس_ورثونورمال_لينير_ينفيرس": "roma.transforms.Orthonormal.linear_inverse",
    "روما_ترانسفورمس_يسوميتري": "roma.transforms.Isometry",
    "روما_ترانسفورمس_يسوميتري_يدينتيتي": "roma.transforms.Isometry.Identity",
    "روما_ترانسفورمس_يسوميتري_يدينتيتي_2": "roma.transforms.Isometry.identity",
    "روما_ترانسفورمس_يسوميتري_يدينتيتي_ليك": "roma.transforms.Isometry.identity_like",
    "روما_مابينجس_بروكروستيس": "roma.mappings.procrustes",
    "روما_مابينجس_بروكروستيس_نيف": "roma.mappings.procrustes_naive",
    "روما_مابينجس_روتفيك_إلى_روتمات": "roma.mappings.rotvec_to_rotmat",
    "روما_مابينجس_روتفيك_إلى_ونيتكوات": "roma.mappings.rotvec_to_unitquat",
    "روما_مابينجس_روتمات_إلى_روتفيك": "roma.mappings.rotmat_to_rotvec",
    "روما_مابينجس_روتمات_إلى_ونيتكوات": "roma.mappings.rotmat_to_unitquat",
    "روما_مابينجس_سبيسيال_بروكروستيس": "roma.mappings.special_procrustes",
    "روما_مابينجس_سبيسيال_بروكروستيس_نيف": "roma.mappings.special_procrustes_naive",
    "روما_مابينجس_سبيسيال_بروكروستيس_ونيتكوات": "roma.mappings.special_procrustes_unitquat",
    "روما_مابينجس_سبيسيال_جرامستشميدت": "roma.mappings.special_gramschmidt",
    "روما_مابينجس_سيماتريكس_إلى_بروجيكتيف_بوينت": "roma.mappings.symmatrix_to_projective_point",
    "روما_مابينجس_سيماتريكسفيك_إلى_ونيتكوات": "roma.mappings.symmatrixvec_to_unitquat",
    "روما_مابينجس_سينك": "roma.mappings.sinc",
    "روما_مابينجس_كوات_كسيزو_إلى_وكسيز": "roma.mappings.quat_xyzw_to_wxyz",
    "روما_مابينجس_كوات_وكسيز_إلى_كسيزو": "roma.mappings.quat_wxyz_to_xyzw",
    "روما_مابينجس_ونيتكوات_إلى_روتفيك": "roma.mappings.unitquat_to_rotvec",
    "روما_مابينجس_ونيتكوات_إلى_روتمات": "roma.mappings.unitquat_to_rotmat",
    "روما_مابينجس_ينف_سينك": "roma.mappings.inv_sinc",
    "روما_وتيلس_روتفيك_جيوديسيك_ديستانك": "roma.utils.rotvec_geodesic_distance",
    "روما_وتيلس_روتفيك_سليرب": "roma.utils.rotvec_slerp",
    "روما_وتيلس_روتفيك_كومبوسيتيون": "roma.utils.rotvec_composition",
    "روما_وتيلس_روتفيك_ينفيرس": "roma.utils.rotvec_inverse",
    "روما_وتيلس_روتمات_جيوديسيك_ديستانك": "roma.utils.rotmat_geodesic_distance",
    "روما_وتيلس_روتمات_جيوديسيك_ديستانك_نيف": "roma.utils.rotmat_geodesic_distance_naive",
    "روما_وتيلس_روتمات_سليرب": "roma.utils.rotmat_slerp",
    "روما_وتيلس_روتمات_كوسين_انجل": "roma.utils.rotmat_cosine_angle",
    "روما_وتيلس_روتمات_كومبوسيتيون": "roma.utils.rotmat_composition",
    "روما_وتيلس_روتمات_ينفيرس": "roma.utils.rotmat_inverse",
    "روما_وتيلس_ريجيد_بوينتس_ريجيستراتيون": "roma.utils.rigid_points_registration",
    "روما_وتيلس_ريجيد_بوينتس_ريجيستراتيون_ونيتكوات": "roma.utils.rigid_points_registration_unitquat",
    "روما_وتيلس_ريجيد_فيكتورس_ريجيستراتيون": "roma.utils.rigid_vectors_registration",
    "روما_وتيلس_ريجيد_فيكتورس_ريجيستراتيون_ونيتكوات": "roma.utils.rigid_vectors_registration_unitquat",
    "روما_وتيلس_عشوائي_روتفيك": "roma.utils.random_rotvec",
    "روما_وتيلس_عشوائي_روتمات": "roma.utils.random_rotmat",
    "روما_وتيلس_عشوائي_ونيتكوات": "roma.utils.random_unitquat",
    "روما_وتيلس_كوات_اكتيون": "roma.utils.quat_action",
    "روما_وتيلس_كوات_ضرب": "roma.utils.quat_product",
    "روما_وتيلس_كوات_كومبوسيتيون": "roma.utils.quat_composition",
    "روما_وتيلس_كوات_كونجوجاتيون": "roma.utils.quat_conjugation",
    "روما_وتيلس_كوات_نورماليز": "roma.utils.quat_normalize",
    "روما_وتيلس_كوات_ينفيرس": "roma.utils.quat_inverse",
    "روما_وتيلس_هل_روتاتيون_ماتريكس": "roma.utils.is_rotation_matrix",
    "روما_وتيلس_هل_ورثونورمال_ماتريكس": "roma.utils.is_orthonormal_matrix",
    "روما_وتيلس_ونيتكوات_جيوديسيك_ديستانك": "roma.utils.unitquat_geodesic_distance",
    "روما_وتيلس_ونيتكوات_سليرب": "roma.utils.unitquat_slerp",
    "روما_وتيلس_ونيتكوات_سليرب_فاست": "roma.utils.unitquat_slerp_fast",
    "روما_وتيلس_يدينتيتي_كوات": "roma.utils.identity_quat",
    "روما_ينتيرنال_اوتوكاست_إلى_عشري_32": "roma.internal.autocast_to_float32",
    "روما_ينتيرنال_اوتوكاست_ديسابليد": "roma.internal.autocast_disabled",
    "روما_ينتيرنال_اوتوكاست_ينابليد": "roma.internal.autocast_enabled",
    "روما_ينتيرنال_سطّح_باتش_ديمس": "roma.internal.flatten_batch_dims",
    "روما_ينتيرنال_ونفلاتين_باتش_ديمس": "roma.internal.unflatten_batch_dims",
    "روما_يولير_روتفيك_إلى_يولير": "roma.euler.rotvec_to_euler",
    "روما_يولير_روتمات_إلى_يولير": "roma.euler.rotmat_to_euler",
    "روما_يولير_ونيتكوات_إلى_يولير": "roma.euler.unitquat_to_euler",
    "روما_يولير_يولير_إلى_روتفيك": "roma.euler.euler_to_rotvec",
    "روما_يولير_يولير_إلى_روتمات": "roma.euler.euler_to_rotmat",
    "روما_يولير_يولير_إلى_ونيتكوات": "roma.euler.euler_to_unitquat",
}

ROMA_CONSTS = {
}

IMPORT_MODULES = ['roma', 'roma.euler', 'roma.internal', 'roma.mappings', 'roma.transforms', 'roma.utils']
IMPORT_CHECK = r"(?<![\w.])(?:roma)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROMA_HELP = [
    "# roma - مكتبة roma للغة APL",
]

_ROMA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _roma_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROMA_CONSTS:
        return ROMA_CONSTS[word]
    if word in ROMA_FUNCS:
        return ROMA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROMA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROMA_TOKEN.sub(_roma_replace, text)
