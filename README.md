Last updated: 2026-12-05

# مكتبة roma للغة APL

مكتبة roma للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `roma`.

## التثبيت

```
عمار مكتبة تحميل roma
```

أو من داخل مشروعك:

```apl
استورد roma
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `roma`، فلازم تكون متسطبة:

```
pip install roma
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 89، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `روما_ترانسفورمس_افين` | `roma.transforms.Affine` | دالة |
| `روما_ترانسفورمس_روتاتيون` | `roma.transforms.Rotation` | دالة |
| `روما_ترانسفورمس_روتاتيون_لينير_نورماليز` | `roma.transforms.Rotation.linear_normalize` | دالة |
| `روما_ترانسفورمس_روتاتيون_ونيت_كوات` | `roma.transforms.RotationUnitQuat` | دالة |
| `روما_ترانسفورمس_روتاتيون_ونيت_كوات_لينير_ابلي` | `roma.transforms.RotationUnitQuat.linear_apply` | دالة |
| `روما_ترانسفورمس_روتاتيون_ونيت_كوات_لينير_كومبوس` | `roma.transforms.RotationUnitQuat.linear_compose` | دالة |
| `روما_ترانسفورمس_روتاتيون_ونيت_كوات_لينير_نورماليز` | `roma.transforms.RotationUnitQuat.linear_normalize` | دالة |
| `روما_ترانسفورمس_روتاتيون_ونيت_كوات_لينير_ينفيرس` | `roma.transforms.RotationUnitQuat.linear_inverse` | دالة |
| `روما_ترانسفورمس_ريجيد` | `roma.transforms.Rigid` | دالة |
| `روما_ترانسفورمس_ريجيد_إلى_ريجيدونيتكوات` | `roma.transforms.Rigid.to_rigidunitquat` | دالة |
| `روما_ترانسفورمس_ريجيد_ونيت_كوات` | `roma.transforms.RigidUnitQuat` | دالة |
| `روما_ترانسفورمس_ريجيد_ونيت_كوات_إلى_ريجيد` | `roma.transforms.RigidUnitQuat.to_rigid` | دالة |
| `روما_ترانسفورمس_ريجيد_ونيت_كوات_إلى_هوموجينياوس` | `roma.transforms.RigidUnitQuat.to_homogeneous` | دالة |
| `روما_ترانسفورمس_ريجيد_ونيت_كوات_فروم_هوموجينياوس` | `roma.transforms.RigidUnitQuat.from_homogeneous` | دالة |
| `روما_ترانسفورمس_لينير` | `roma.transforms.Linear` | دالة |
| `روما_ترانسفورمس_لينير_ابلي` | `roma.transforms.Linear.apply` | دالة |
| `روما_ترانسفورمس_لينير_كلون` | `roma.transforms.Linear.clone` | دالة |
| `روما_ترانسفورمس_لينير_كومبوس` | `roma.transforms.Linear.compose` | دالة |
| `روما_ترانسفورمس_لينير_لينير_ابلي` | `roma.transforms.Linear.linear_apply` | دالة |
| `روما_ترانسفورمس_لينير_لينير_كومبوس` | `roma.transforms.Linear.linear_compose` | دالة |
| `روما_ترانسفورمس_لينير_لينير_نورماليز` | `roma.transforms.Linear.linear_normalize` | دالة |
| `روما_ترانسفورمس_لينير_لينير_ينفيرس` | `roma.transforms.Linear.linear_inverse` | دالة |
| `روما_ترانسفورمس_لينير_نورماليز` | `roma.transforms.Linear.normalize` | دالة |
| `روما_ترانسفورمس_لينير_ينفيرس` | `roma.transforms.Linear.inverse` | دالة |
| `روما_ترانسفورمس_ورثونورمال` | `roma.transforms.Orthonormal` | دالة |
| `روما_ترانسفورمس_ورثونورمال_لينير_نورماليز` | `roma.transforms.Orthonormal.linear_normalize` | دالة |
| `روما_ترانسفورمس_ورثونورمال_لينير_ينفيرس` | `roma.transforms.Orthonormal.linear_inverse` | دالة |
| `روما_ترانسفورمس_يسوميتري` | `roma.transforms.Isometry` | دالة |
| `روما_ترانسفورمس_يسوميتري_يدينتيتي` | `roma.transforms.Isometry.Identity` | دالة |
| `روما_ترانسفورمس_يسوميتري_يدينتيتي_2` | `roma.transforms.Isometry.identity` | دالة |
| `روما_ترانسفورمس_يسوميتري_يدينتيتي_ليك` | `roma.transforms.Isometry.identity_like` | دالة |
| `روما_مابينجس_بروكروستيس` | `roma.mappings.procrustes` | دالة |
| `روما_مابينجس_بروكروستيس_نيف` | `roma.mappings.procrustes_naive` | دالة |
| `روما_مابينجس_روتفيك_إلى_روتمات` | `roma.mappings.rotvec_to_rotmat` | دالة |
| `روما_مابينجس_روتفيك_إلى_ونيتكوات` | `roma.mappings.rotvec_to_unitquat` | دالة |
| `روما_مابينجس_روتمات_إلى_روتفيك` | `roma.mappings.rotmat_to_rotvec` | دالة |
| `روما_مابينجس_روتمات_إلى_ونيتكوات` | `roma.mappings.rotmat_to_unitquat` | دالة |
| `روما_مابينجس_سبيسيال_بروكروستيس` | `roma.mappings.special_procrustes` | دالة |
| `روما_مابينجس_سبيسيال_بروكروستيس_نيف` | `roma.mappings.special_procrustes_naive` | دالة |
| `روما_مابينجس_سبيسيال_بروكروستيس_ونيتكوات` | `roma.mappings.special_procrustes_unitquat` | دالة |
| `روما_مابينجس_سبيسيال_جرامستشميدت` | `roma.mappings.special_gramschmidt` | دالة |
| `روما_مابينجس_سيماتريكس_إلى_بروجيكتيف_بوينت` | `roma.mappings.symmatrix_to_projective_point` | دالة |
| `روما_مابينجس_سيماتريكسفيك_إلى_ونيتكوات` | `roma.mappings.symmatrixvec_to_unitquat` | دالة |
| `روما_مابينجس_سينك` | `roma.mappings.sinc` | دالة |
| `روما_مابينجس_كوات_كسيزو_إلى_وكسيز` | `roma.mappings.quat_xyzw_to_wxyz` | دالة |
| `روما_مابينجس_كوات_وكسيز_إلى_كسيزو` | `roma.mappings.quat_wxyz_to_xyzw` | دالة |
| `روما_مابينجس_ونيتكوات_إلى_روتفيك` | `roma.mappings.unitquat_to_rotvec` | دالة |
| `روما_مابينجس_ونيتكوات_إلى_روتمات` | `roma.mappings.unitquat_to_rotmat` | دالة |
| `روما_مابينجس_ينف_سينك` | `roma.mappings.inv_sinc` | دالة |
| `روما_وتيلس_روتفيك_جيوديسيك_ديستانك` | `roma.utils.rotvec_geodesic_distance` | دالة |
| `روما_وتيلس_روتفيك_سليرب` | `roma.utils.rotvec_slerp` | دالة |
| `روما_وتيلس_روتفيك_كومبوسيتيون` | `roma.utils.rotvec_composition` | دالة |
| `روما_وتيلس_روتفيك_ينفيرس` | `roma.utils.rotvec_inverse` | دالة |
| `روما_وتيلس_روتمات_جيوديسيك_ديستانك` | `roma.utils.rotmat_geodesic_distance` | دالة |
| `روما_وتيلس_روتمات_جيوديسيك_ديستانك_نيف` | `roma.utils.rotmat_geodesic_distance_naive` | دالة |
| `روما_وتيلس_روتمات_سليرب` | `roma.utils.rotmat_slerp` | دالة |
| `روما_وتيلس_روتمات_كوسين_انجل` | `roma.utils.rotmat_cosine_angle` | دالة |
| `روما_وتيلس_روتمات_كومبوسيتيون` | `roma.utils.rotmat_composition` | دالة |
| `روما_وتيلس_روتمات_ينفيرس` | `roma.utils.rotmat_inverse` | دالة |
| `روما_وتيلس_ريجيد_بوينتس_ريجيستراتيون` | `roma.utils.rigid_points_registration` | دالة |
| `روما_وتيلس_ريجيد_بوينتس_ريجيستراتيون_ونيتكوات` | `roma.utils.rigid_points_registration_unitquat` | دالة |
| `روما_وتيلس_ريجيد_فيكتورس_ريجيستراتيون` | `roma.utils.rigid_vectors_registration` | دالة |
| `روما_وتيلس_ريجيد_فيكتورس_ريجيستراتيون_ونيتكوات` | `roma.utils.rigid_vectors_registration_unitquat` | دالة |
| `روما_وتيلس_عشوائي_روتفيك` | `roma.utils.random_rotvec` | دالة |
| `روما_وتيلس_عشوائي_روتمات` | `roma.utils.random_rotmat` | دالة |
| `روما_وتيلس_عشوائي_ونيتكوات` | `roma.utils.random_unitquat` | دالة |
| `روما_وتيلس_كوات_اكتيون` | `roma.utils.quat_action` | دالة |
| `روما_وتيلس_كوات_ضرب` | `roma.utils.quat_product` | دالة |
| `روما_وتيلس_كوات_كومبوسيتيون` | `roma.utils.quat_composition` | دالة |
| `روما_وتيلس_كوات_كونجوجاتيون` | `roma.utils.quat_conjugation` | دالة |
| `روما_وتيلس_كوات_نورماليز` | `roma.utils.quat_normalize` | دالة |
| `روما_وتيلس_كوات_ينفيرس` | `roma.utils.quat_inverse` | دالة |
| `روما_وتيلس_هل_روتاتيون_ماتريكس` | `roma.utils.is_rotation_matrix` | دالة |
| `روما_وتيلس_هل_ورثونورمال_ماتريكس` | `roma.utils.is_orthonormal_matrix` | دالة |
| `روما_وتيلس_ونيتكوات_جيوديسيك_ديستانك` | `roma.utils.unitquat_geodesic_distance` | دالة |
| `روما_وتيلس_ونيتكوات_سليرب` | `roma.utils.unitquat_slerp` | دالة |
| `روما_وتيلس_ونيتكوات_سليرب_فاست` | `roma.utils.unitquat_slerp_fast` | دالة |
| `روما_وتيلس_يدينتيتي_كوات` | `roma.utils.identity_quat` | دالة |
| `روما_ينتيرنال_اوتوكاست_إلى_عشري_32` | `roma.internal.autocast_to_float32` | دالة |
| `روما_ينتيرنال_اوتوكاست_ديسابليد` | `roma.internal.autocast_disabled` | دالة |
| `روما_ينتيرنال_اوتوكاست_ينابليد` | `roma.internal.autocast_enabled` | دالة |
| `روما_ينتيرنال_سطّح_باتش_ديمس` | `roma.internal.flatten_batch_dims` | دالة |
| `روما_ينتيرنال_ونفلاتين_باتش_ديمس` | `roma.internal.unflatten_batch_dims` | دالة |
| `روما_يولير_روتفيك_إلى_يولير` | `roma.euler.rotvec_to_euler` | دالة |
| `روما_يولير_روتمات_إلى_يولير` | `roma.euler.rotmat_to_euler` | دالة |
| `روما_يولير_ونيتكوات_إلى_يولير` | `roma.euler.unitquat_to_euler` | دالة |
| `روما_يولير_يولير_إلى_روتفيك` | `roma.euler.euler_to_rotvec` | دالة |
| `روما_يولير_يولير_إلى_روتمات` | `roma.euler.euler_to_rotmat` | دالة |
| `روما_يولير_يولير_إلى_ونيتكوات` | `roma.euler.euler_to_unitquat` | دالة |
