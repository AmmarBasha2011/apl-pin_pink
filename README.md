Last updated: 2026-12-05

# مكتبة pin_pink للغة APL

مكتبة pink للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pink`.

## التثبيت

```
عمار مكتبة تحميل pin_pink
```

أو من داخل مشروعك:

```apl
استورد pink
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pink`، فلازم تكون متسطبة:

```
pip install pin-pink
```

## الكلمات اللي بتضيفها

**111 عنصراً عربياً** (الدوال: 106، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بينك_باريرس_بارير_بارير` | `pink.barriers.barrier.Barrier` | دالة |
| `بينك_باريرس_بارير_بارير_كومبوت_بارير` | `pink.barriers.barrier.Barrier.compute_barrier` | دالة |
| `بينك_باريرس_بارير_بارير_كومبوت_جاكوبيان` | `pink.barriers.barrier.Barrier.compute_jacobian` | دالة |
| `بينك_باريرس_بارير_بارير_كومبوت_ساف_ديسبلاسيمينت` | `pink.barriers.barrier.Barrier.compute_safe_displacement` | دالة |
| `بينك_باريرس_بارير_بارير_كومبوت_قب_وبجيكتيف` | `pink.barriers.barrier.Barrier.compute_qp_objective` | دالة |
| `بينك_باريرس_بارير_بارير_كومبوت_قب_ينيكواليتيس` | `pink.barriers.barrier.Barrier.compute_qp_inequalities` | دالة |
| `بينك_باريرس_بودي_سفيريكال_بارير_بودي_سفيريكال_بارير` | `pink.barriers.body_spherical_barrier.BodySphericalBarrier` | دالة |
| `بينك_باريرس_بودي_سفيريكال_بارير_بودي_سفيريكال_بارير_كومبوت_بارير` | `pink.barriers.body_spherical_barrier.BodySphericalBarrier.compute_barrier` | دالة |
| `بينك_باريرس_بودي_سفيريكال_بارير_بودي_سفيريكال_بارير_كومبوت_جاكوبيان` | `pink.barriers.body_spherical_barrier.BodySphericalBarrier.compute_jacobian` | دالة |
| `بينك_باريرس_بوسيتيون_بارير_بوسيتيون_بارير` | `pink.barriers.position_barrier.PositionBarrier` | دالة |
| `بينك_باريرس_بوسيتيون_بارير_بوسيتيون_بارير_كومبوت_بارير` | `pink.barriers.position_barrier.PositionBarrier.compute_barrier` | دالة |
| `بينك_باريرس_بوسيتيون_بارير_بوسيتيون_بارير_كومبوت_جاكوبيان` | `pink.barriers.position_barrier.PositionBarrier.compute_jacobian` | دالة |
| `بينك_باريرس_سيلف_كوليسيون_بارير_سيلف_كوليسيون_بارير` | `pink.barriers.self_collision_barrier.SelfCollisionBarrier` | دالة |
| `بينك_باريرس_سيلف_كوليسيون_بارير_سيلف_كوليسيون_بارير_كومبوت_بارير` | `pink.barriers.self_collision_barrier.SelfCollisionBarrier.compute_barrier` | دالة |
| `بينك_باريرس_سيلف_كوليسيون_بارير_سيلف_كوليسيون_بارير_كومبوت_جاكوبيان` | `pink.barriers.self_collision_barrier.SelfCollisionBarrier.compute_jacobian` | دالة |
| `بينك_تاسكس_بوستور_تاسك_بوستور_تاسك` | `pink.tasks.posture_task.PostureTask` | دالة |
| `بينك_تاسكس_بوستور_تاسك_بوستور_تاسك_ضبط_تارجيت` | `pink.tasks.posture_task.PostureTask.set_target` | دالة |
| `بينك_تاسكس_بوستور_تاسك_بوستور_تاسك_ضبط_تارجيت_فروم_كونفيجوراتيون` | `pink.tasks.posture_task.PostureTask.set_target_from_configuration` | دالة |
| `بينك_تاسكس_بوستور_تاسك_بوستور_تاسك_كومبوت_جاكوبيان` | `pink.tasks.posture_task.PostureTask.compute_jacobian` | دالة |
| `بينك_تاسكس_بوستور_تاسك_بوستور_تاسك_كومبوت_خطأ` | `pink.tasks.posture_task.PostureTask.compute_error` | دالة |
| `بينك_تاسكس_تاسك_تاسك` | `pink.tasks.task.Task` | دالة |
| `بينك_تاسكس_تاسك_تاسك_كومبوت_جاكوبيان` | `pink.tasks.task.Task.compute_jacobian` | دالة |
| `بينك_تاسكس_تاسك_تاسك_كومبوت_خطأ` | `pink.tasks.task.Task.compute_error` | دالة |
| `بينك_تاسكس_تاسك_تاسك_كومبوت_قب_وبجيكتيف` | `pink.tasks.task.Task.compute_qp_objective` | دالة |
| `بينك_تاسكس_جوينت_فيلوسيتي_تاسك_جوينت_فيلوسيتي_تاسك` | `pink.tasks.joint_velocity_task.JointVelocityTask` | دالة |
| `بينك_تاسكس_جوينت_فيلوسيتي_تاسك_جوينت_فيلوسيتي_تاسك_ضبط_تارجيت` | `pink.tasks.joint_velocity_task.JointVelocityTask.set_target` | دالة |
| `بينك_تاسكس_جوينت_فيلوسيتي_تاسك_جوينت_فيلوسيتي_تاسك_كومبوت_جاكوبيان` | `pink.tasks.joint_velocity_task.JointVelocityTask.compute_jacobian` | دالة |
| `بينك_تاسكس_جوينت_فيلوسيتي_تاسك_جوينت_فيلوسيتي_تاسك_كومبوت_خطأ` | `pink.tasks.joint_velocity_task.JointVelocityTask.compute_error` | دالة |
| `بينك_تاسكس_جوينت_كاوبلينج_تاسك_جوينت_كاوبلينج_تاسك` | `pink.tasks.joint_coupling_task.JointCouplingTask` | دالة |
| `بينك_تاسكس_دامبينج_تاسك_دامبينج_تاسك` | `pink.tasks.damping_task.DampingTask` | دالة |
| `بينك_تاسكس_دامبينج_تاسك_دامبينج_تاسك_كومبوت_خطأ` | `pink.tasks.damping_task.DampingTask.compute_error` | دالة |
| `بينك_تاسكس_رولينج_تاسك_رولينج_تاسك` | `pink.tasks.rolling_task.RollingTask` | دالة |
| `بينك_تاسكس_رولينج_تاسك_رولينج_تاسك_كومبوت_جاكوبيان` | `pink.tasks.rolling_task.RollingTask.compute_jacobian` | دالة |
| `بينك_تاسكس_رولينج_تاسك_رولينج_تاسك_كومبوت_خطأ` | `pink.tasks.rolling_task.RollingTask.compute_error` | دالة |
| `بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك` | `pink.tasks.relative_frame_task.RelativeFrameTask` | دالة |
| `بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_ضبط_بوسيتيون_كوست` | `pink.tasks.relative_frame_task.RelativeFrameTask.set_position_cost` | دالة |
| `بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_ضبط_تارجيت` | `pink.tasks.relative_frame_task.RelativeFrameTask.set_target` | دالة |
| `بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_ضبط_تارجيت_فروم_كونفيجوراتيون` | `pink.tasks.relative_frame_task.RelativeFrameTask.set_target_from_configuration` | دالة |
| `بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_ضبط_ورينتاتيون_كوست` | `pink.tasks.relative_frame_task.RelativeFrameTask.set_orientation_cost` | دالة |
| `بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_كومبوت_جاكوبيان` | `pink.tasks.relative_frame_task.RelativeFrameTask.compute_jacobian` | دالة |
| `بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_كومبوت_خطأ` | `pink.tasks.relative_frame_task.RelativeFrameTask.compute_error` | دالة |
| `بينك_تاسكس_فرام_تاسك_فرام_تاسك` | `pink.tasks.frame_task.FrameTask` | دالة |
| `بينك_تاسكس_فرام_تاسك_فرام_تاسك_ضبط_بوسيتيون_كوست` | `pink.tasks.frame_task.FrameTask.set_position_cost` | دالة |
| `بينك_تاسكس_فرام_تاسك_فرام_تاسك_ضبط_تارجيت` | `pink.tasks.frame_task.FrameTask.set_target` | دالة |
| `بينك_تاسكس_فرام_تاسك_فرام_تاسك_ضبط_تارجيت_فروم_كونفيجوراتيون` | `pink.tasks.frame_task.FrameTask.set_target_from_configuration` | دالة |
| `بينك_تاسكس_فرام_تاسك_فرام_تاسك_ضبط_ورينتاتيون_كوست` | `pink.tasks.frame_task.FrameTask.set_orientation_cost` | دالة |
| `بينك_تاسكس_فرام_تاسك_فرام_تاسك_كومبوت_جاكوبيان` | `pink.tasks.frame_task.FrameTask.compute_jacobian` | دالة |
| `بينك_تاسكس_فرام_تاسك_فرام_تاسك_كومبوت_خطأ` | `pink.tasks.frame_task.FrameTask.compute_error` | دالة |
| `بينك_تاسكس_كوم_تاسك_كوم_تاسك` | `pink.tasks.com_task.ComTask` | دالة |
| `بينك_تاسكس_كوم_تاسك_كوم_تاسك_ضبط_تارجيت` | `pink.tasks.com_task.ComTask.set_target` | دالة |
| `بينك_تاسكس_كوم_تاسك_كوم_تاسك_ضبط_تارجيت_فروم_كونفيجوراتيون` | `pink.tasks.com_task.ComTask.set_target_from_configuration` | دالة |
| `بينك_تاسكس_كوم_تاسك_كوم_تاسك_ضبط_كوست` | `pink.tasks.com_task.ComTask.set_cost` | دالة |
| `بينك_تاسكس_كوم_تاسك_كوم_تاسك_كومبوت_جاكوبيان` | `pink.tasks.com_task.ComTask.compute_jacobian` | دالة |
| `بينك_تاسكس_كوم_تاسك_كوم_تاسك_كومبوت_خطأ` | `pink.tasks.com_task.ComTask.compute_error` | دالة |
| `بينك_تاسكس_لو_اكسيليراتيون_تاسك_لو_اكسيليراتيون_تاسك` | `pink.tasks.low_acceleration_task.LowAccelerationTask` | دالة |
| `بينك_تاسكس_لو_اكسيليراتيون_تاسك_لو_اكسيليراتيون_تاسك_ضبط_آخر_ينتيجراتيون` | `pink.tasks.low_acceleration_task.LowAccelerationTask.set_last_integration` | دالة |
| `بينك_تاسكس_لو_اكسيليراتيون_تاسك_لو_اكسيليراتيون_تاسك_كومبوت_خطأ` | `pink.tasks.low_acceleration_task.LowAccelerationTask.compute_error` | دالة |
| `بينك_تاسكس_لينير_هولونوميك_تاسك_لينير_هولونوميك_تاسك` | `pink.tasks.linear_holonomic_task.LinearHolonomicTask` | دالة |
| `بينك_تاسكس_لينير_هولونوميك_تاسك_لينير_هولونوميك_تاسك_كومبوت_جاكوبيان` | `pink.tasks.linear_holonomic_task.LinearHolonomicTask.compute_jacobian` | دالة |
| `بينك_تاسكس_لينير_هولونوميك_تاسك_لينير_هولونوميك_تاسك_كومبوت_خطأ` | `pink.tasks.linear_holonomic_task.LinearHolonomicTask.compute_error` | دالة |
| `بينك_تاسكس_مانيبولابيليتي_تاسك_تشيك_ريفولوت_مسار` | `pink.tasks.manipulability_task.check_revolute_path` | دالة |
| `بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك` | `pink.tasks.manipulability_task.ManipulabilityTask` | دالة |
| `بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك_كومبوت_جاكوبيان` | `pink.tasks.manipulability_task.ManipulabilityTask.compute_jacobian` | دالة |
| `بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك_كومبوت_خطأ` | `pink.tasks.manipulability_task.ManipulabilityTask.compute_error` | دالة |
| `بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك_كومبوت_كينيماتيك_هيسيان` | `pink.tasks.manipulability_task.ManipulabilityTask.compute_kinematic_hessian` | دالة |
| `بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك_كومبوت_مانيبولابيليتي` | `pink.tasks.manipulability_task.ManipulabilityTask.compute_manipulability` | دالة |
| `بينك_تاسكس_ومنيوهيل_تاسك_ومنيوهيل_تاسك` | `pink.tasks.omniwheel_task.OmniwheelTask` | دالة |
| `بينك_تاسكس_ومنيوهيل_تاسك_ومنيوهيل_تاسك_كومبوت_جاكوبيان` | `pink.tasks.omniwheel_task.OmniwheelTask.compute_jacobian` | دالة |
| `بينك_تاسكس_ومنيوهيل_تاسك_ومنيوهيل_تاسك_كومبوت_خطأ` | `pink.tasks.omniwheel_task.OmniwheelTask.compute_error` | دالة |
| `بينك_فيسواليزاتيون_بدء_فيسير_فيسواليزير` | `pink.visualization.start_viser_visualizer` | دالة |
| `بينك_فيسواليزاتيون_بدء_ميشكات_فيسواليزير` | `pink.visualization.start_meshcat_visualizer` | دالة |
| `بينك_كونفيجوراتيون_كونفيجوراتيون` | `pink.configuration.Configuration` | دالة |
| `بينك_كونفيجوراتيون_كونفيجوراتيون_تشيك_ليميتس` | `pink.configuration.Configuration.check_limits` | دالة |
| `بينك_كونفيجوراتيون_كونفيجوراتيون_جلب_ترانسفورم` | `pink.configuration.Configuration.get_transform` | دالة |
| `بينك_كونفيجوراتيون_كونفيجوراتيون_جلب_ترانسفورم_فرام_إلى_ورلد` | `pink.configuration.Configuration.get_transform_frame_to_world` | دالة |
| `بينك_كونفيجوراتيون_كونفيجوراتيون_جلب_فرام_جاكوبيان` | `pink.configuration.Configuration.get_frame_jacobian` | دالة |
| `بينك_كونفيجوراتيون_كونفيجوراتيون_حدّث` | `pink.configuration.Configuration.update` | دالة |
| `بينك_كونفيجوراتيون_كونفيجوراتيون_ينتيجرات` | `pink.configuration.Configuration.integrate` | دالة |
| `بينك_كونفيجوراتيون_كونفيجوراتيون_ينتيجرات_ينبلاك` | `pink.configuration.Configuration.integrate_inplace` | دالة |
| `بينك_ليميتس_اكسيليراتيون_حد_اكسيليراتيون_حد` | `pink.limits.acceleration_limit.AccelerationLimit` | دالة |
| `بينك_ليميتس_اكسيليراتيون_حد_اكسيليراتيون_حد_ضبط_آخر_ينتيجراتيون` | `pink.limits.acceleration_limit.AccelerationLimit.set_last_integration` | دالة |
| `بينك_ليميتس_اكسيليراتيون_حد_اكسيليراتيون_حد_كومبوت_قب_ينيكواليتيس` | `pink.limits.acceleration_limit.AccelerationLimit.compute_qp_inequalities` | دالة |
| `بينك_ليميتس_حد_حد` | `pink.limits.limit.Limit` | دالة |
| `بينك_ليميتس_حد_حد_كومبوت_قب_ينيكواليتيس` | `pink.limits.limit.Limit.compute_qp_inequalities` | دالة |
| `بينك_ليميتس_فلوتينج_أساس_فيلوسيتي_حد_فلوتينج_أساس_فيلوسيتي_حد` | `pink.limits.floating_base_velocity_limit.FloatingBaseVelocityLimit` | دالة |
| `بينك_ليميتس_فلوتينج_أساس_فيلوسيتي_حد_فلوتينج_أساس_فيلوسيتي_حد_كومبوت_قب_ينيكواليتيس` | `pink.limits.floating_base_velocity_limit.FloatingBaseVelocityLimit.compute_qp_inequalities` | دالة |
| `بينك_ليميتس_فيلوسيتي_حد_فيلوسيتي_حد` | `pink.limits.velocity_limit.VelocityLimit` | دالة |
| `بينك_ليميتس_فيلوسيتي_حد_فيلوسيتي_حد_كومبوت_قب_ينيكواليتيس` | `pink.limits.velocity_limit.VelocityLimit.compute_qp_inequalities` | دالة |
| `بينك_ليميتس_كونفيجوراتيون_حد_كونفيجوراتيون_حد` | `pink.limits.configuration_limit.ConfigurationLimit` | دالة |
| `بينك_ليميتس_كونفيجوراتيون_حد_كونفيجوراتيون_حد_كومبوت_قب_ينيكواليتيس` | `pink.limits.configuration_limit.ConfigurationLimit.compute_qp_inequalities` | دالة |
| `بينك_وتيلس_بروسيس_كوليسيون_أزواج` | `pink.utils.process_collision_pairs` | دالة |
| `بينك_وتيلس_جلب_جوينت_يدكس` | `pink.utils.get_joint_idx` | دالة |
| `بينك_وتيلس_جلب_روت_جوينت_ديم` | `pink.utils.get_root_joint_dim` | دالة |
| `بينك_وتيلس_فيكتور_سباك` | `pink.utils.VectorSpace` | دالة |
| `بينك_وتيلس_كوستوم_كونفيجوراتيون_فيكتور` | `pink.utils.custom_configuration_vector` | دالة |
| `بينك_يكسيبتيونس_بينك_خطأ` | `pink.exceptions.PinkError` | دالة |
| `بينك_يكسيبتيونس_تارجيت_نوت_ضبط` | `pink.exceptions.TargetNotSet` | دالة |
| `بينك_يكسيبتيونس_تاسك_جاكوبيان_نوت_ضبط` | `pink.exceptions.TaskJacobianNotSet` | دالة |
| `بينك_يكسيبتيونس_تاسك_ديفينيتيون_خطأ` | `pink.exceptions.TaskDefinitionError` | دالة |
| `بينك_يكسيبتيونس_فرام_نوت_فاوند` | `pink.exceptions.FrameNotFound` | دالة |
| `بينك_يكسيبتيونس_كونفيجوراتيون_خطأ` | `pink.exceptions.ConfigurationError` | دالة |
| `بينك_يكسيبتيونس_نو_بوسيتيون_حد_بروفيديد` | `pink.exceptions.NoPositionLimitProvided` | دالة |
| `بينك_يكسيبتيونس_نو_سولوتيون_فاوند` | `pink.exceptions.NoSolutionFound` | دالة |
| `بينك_يكسيبتيونس_نوت_ويثين_كونفيجوراتيون_ليميتس` | `pink.exceptions.NotWithinConfigurationLimits` | دالة |
| `بينك_يكسيبتيونس_نيجاتيف_مينيموم_ديستانك` | `pink.exceptions.NegativeMinimumDistance` | دالة |
| `بينك_يكسيبتيونس_ينفاليد_كوليسيون_أزواج` | `pink.exceptions.InvalidCollisionPairs` | دالة |
| `بينك_ليميتس_اكسيليراتيون_حد_TYPE_تشيكينج` | `pink.limits.acceleration_limit.TYPE_CHECKING` | ثابت |
| `بينك_ليميتس_حد_TYPE_تشيكينج` | `pink.limits.limit.TYPE_CHECKING` | ثابت |
| `بينك_ليميتس_فلوتينج_أساس_فيلوسيتي_حد_TYPE_تشيكينج` | `pink.limits.floating_base_velocity_limit.TYPE_CHECKING` | ثابت |
| `بينك_ليميتس_فيلوسيتي_حد_TYPE_تشيكينج` | `pink.limits.velocity_limit.TYPE_CHECKING` | ثابت |
| `بينك_ليميتس_كونفيجوراتيون_حد_TYPE_تشيكينج` | `pink.limits.configuration_limit.TYPE_CHECKING` | ثابت |
