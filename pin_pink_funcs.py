"""مولّد تلقائياً — مكتبة pin_pink لـ APL.

مكتبة pink للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pink، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIN_PINK_FUNCS = {
    "بينك_باريرس_بارير_بارير": "pink.barriers.barrier.Barrier",
    "بينك_باريرس_بارير_بارير_كومبوت_بارير": "pink.barriers.barrier.Barrier.compute_barrier",
    "بينك_باريرس_بارير_بارير_كومبوت_جاكوبيان": "pink.barriers.barrier.Barrier.compute_jacobian",
    "بينك_باريرس_بارير_بارير_كومبوت_ساف_ديسبلاسيمينت": "pink.barriers.barrier.Barrier.compute_safe_displacement",
    "بينك_باريرس_بارير_بارير_كومبوت_قب_وبجيكتيف": "pink.barriers.barrier.Barrier.compute_qp_objective",
    "بينك_باريرس_بارير_بارير_كومبوت_قب_ينيكواليتيس": "pink.barriers.barrier.Barrier.compute_qp_inequalities",
    "بينك_باريرس_بودي_سفيريكال_بارير_بودي_سفيريكال_بارير": "pink.barriers.body_spherical_barrier.BodySphericalBarrier",
    "بينك_باريرس_بودي_سفيريكال_بارير_بودي_سفيريكال_بارير_كومبوت_بارير": "pink.barriers.body_spherical_barrier.BodySphericalBarrier.compute_barrier",
    "بينك_باريرس_بودي_سفيريكال_بارير_بودي_سفيريكال_بارير_كومبوت_جاكوبيان": "pink.barriers.body_spherical_barrier.BodySphericalBarrier.compute_jacobian",
    "بينك_باريرس_بوسيتيون_بارير_بوسيتيون_بارير": "pink.barriers.position_barrier.PositionBarrier",
    "بينك_باريرس_بوسيتيون_بارير_بوسيتيون_بارير_كومبوت_بارير": "pink.barriers.position_barrier.PositionBarrier.compute_barrier",
    "بينك_باريرس_بوسيتيون_بارير_بوسيتيون_بارير_كومبوت_جاكوبيان": "pink.barriers.position_barrier.PositionBarrier.compute_jacobian",
    "بينك_باريرس_سيلف_كوليسيون_بارير_سيلف_كوليسيون_بارير": "pink.barriers.self_collision_barrier.SelfCollisionBarrier",
    "بينك_باريرس_سيلف_كوليسيون_بارير_سيلف_كوليسيون_بارير_كومبوت_بارير": "pink.barriers.self_collision_barrier.SelfCollisionBarrier.compute_barrier",
    "بينك_باريرس_سيلف_كوليسيون_بارير_سيلف_كوليسيون_بارير_كومبوت_جاكوبيان": "pink.barriers.self_collision_barrier.SelfCollisionBarrier.compute_jacobian",
    "بينك_تاسكس_بوستور_تاسك_بوستور_تاسك": "pink.tasks.posture_task.PostureTask",
    "بينك_تاسكس_بوستور_تاسك_بوستور_تاسك_ضبط_تارجيت": "pink.tasks.posture_task.PostureTask.set_target",
    "بينك_تاسكس_بوستور_تاسك_بوستور_تاسك_ضبط_تارجيت_فروم_كونفيجوراتيون": "pink.tasks.posture_task.PostureTask.set_target_from_configuration",
    "بينك_تاسكس_بوستور_تاسك_بوستور_تاسك_كومبوت_جاكوبيان": "pink.tasks.posture_task.PostureTask.compute_jacobian",
    "بينك_تاسكس_بوستور_تاسك_بوستور_تاسك_كومبوت_خطأ": "pink.tasks.posture_task.PostureTask.compute_error",
    "بينك_تاسكس_تاسك_تاسك": "pink.tasks.task.Task",
    "بينك_تاسكس_تاسك_تاسك_كومبوت_جاكوبيان": "pink.tasks.task.Task.compute_jacobian",
    "بينك_تاسكس_تاسك_تاسك_كومبوت_خطأ": "pink.tasks.task.Task.compute_error",
    "بينك_تاسكس_تاسك_تاسك_كومبوت_قب_وبجيكتيف": "pink.tasks.task.Task.compute_qp_objective",
    "بينك_تاسكس_جوينت_فيلوسيتي_تاسك_جوينت_فيلوسيتي_تاسك": "pink.tasks.joint_velocity_task.JointVelocityTask",
    "بينك_تاسكس_جوينت_فيلوسيتي_تاسك_جوينت_فيلوسيتي_تاسك_ضبط_تارجيت": "pink.tasks.joint_velocity_task.JointVelocityTask.set_target",
    "بينك_تاسكس_جوينت_فيلوسيتي_تاسك_جوينت_فيلوسيتي_تاسك_كومبوت_جاكوبيان": "pink.tasks.joint_velocity_task.JointVelocityTask.compute_jacobian",
    "بينك_تاسكس_جوينت_فيلوسيتي_تاسك_جوينت_فيلوسيتي_تاسك_كومبوت_خطأ": "pink.tasks.joint_velocity_task.JointVelocityTask.compute_error",
    "بينك_تاسكس_جوينت_كاوبلينج_تاسك_جوينت_كاوبلينج_تاسك": "pink.tasks.joint_coupling_task.JointCouplingTask",
    "بينك_تاسكس_دامبينج_تاسك_دامبينج_تاسك": "pink.tasks.damping_task.DampingTask",
    "بينك_تاسكس_دامبينج_تاسك_دامبينج_تاسك_كومبوت_خطأ": "pink.tasks.damping_task.DampingTask.compute_error",
    "بينك_تاسكس_رولينج_تاسك_رولينج_تاسك": "pink.tasks.rolling_task.RollingTask",
    "بينك_تاسكس_رولينج_تاسك_رولينج_تاسك_كومبوت_جاكوبيان": "pink.tasks.rolling_task.RollingTask.compute_jacobian",
    "بينك_تاسكس_رولينج_تاسك_رولينج_تاسك_كومبوت_خطأ": "pink.tasks.rolling_task.RollingTask.compute_error",
    "بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك": "pink.tasks.relative_frame_task.RelativeFrameTask",
    "بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_ضبط_بوسيتيون_كوست": "pink.tasks.relative_frame_task.RelativeFrameTask.set_position_cost",
    "بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_ضبط_تارجيت": "pink.tasks.relative_frame_task.RelativeFrameTask.set_target",
    "بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_ضبط_تارجيت_فروم_كونفيجوراتيون": "pink.tasks.relative_frame_task.RelativeFrameTask.set_target_from_configuration",
    "بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_ضبط_ورينتاتيون_كوست": "pink.tasks.relative_frame_task.RelativeFrameTask.set_orientation_cost",
    "بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_كومبوت_جاكوبيان": "pink.tasks.relative_frame_task.RelativeFrameTask.compute_jacobian",
    "بينك_تاسكس_ريلاتيف_فرام_تاسك_ريلاتيف_فرام_تاسك_كومبوت_خطأ": "pink.tasks.relative_frame_task.RelativeFrameTask.compute_error",
    "بينك_تاسكس_فرام_تاسك_فرام_تاسك": "pink.tasks.frame_task.FrameTask",
    "بينك_تاسكس_فرام_تاسك_فرام_تاسك_ضبط_بوسيتيون_كوست": "pink.tasks.frame_task.FrameTask.set_position_cost",
    "بينك_تاسكس_فرام_تاسك_فرام_تاسك_ضبط_تارجيت": "pink.tasks.frame_task.FrameTask.set_target",
    "بينك_تاسكس_فرام_تاسك_فرام_تاسك_ضبط_تارجيت_فروم_كونفيجوراتيون": "pink.tasks.frame_task.FrameTask.set_target_from_configuration",
    "بينك_تاسكس_فرام_تاسك_فرام_تاسك_ضبط_ورينتاتيون_كوست": "pink.tasks.frame_task.FrameTask.set_orientation_cost",
    "بينك_تاسكس_فرام_تاسك_فرام_تاسك_كومبوت_جاكوبيان": "pink.tasks.frame_task.FrameTask.compute_jacobian",
    "بينك_تاسكس_فرام_تاسك_فرام_تاسك_كومبوت_خطأ": "pink.tasks.frame_task.FrameTask.compute_error",
    "بينك_تاسكس_كوم_تاسك_كوم_تاسك": "pink.tasks.com_task.ComTask",
    "بينك_تاسكس_كوم_تاسك_كوم_تاسك_ضبط_تارجيت": "pink.tasks.com_task.ComTask.set_target",
    "بينك_تاسكس_كوم_تاسك_كوم_تاسك_ضبط_تارجيت_فروم_كونفيجوراتيون": "pink.tasks.com_task.ComTask.set_target_from_configuration",
    "بينك_تاسكس_كوم_تاسك_كوم_تاسك_ضبط_كوست": "pink.tasks.com_task.ComTask.set_cost",
    "بينك_تاسكس_كوم_تاسك_كوم_تاسك_كومبوت_جاكوبيان": "pink.tasks.com_task.ComTask.compute_jacobian",
    "بينك_تاسكس_كوم_تاسك_كوم_تاسك_كومبوت_خطأ": "pink.tasks.com_task.ComTask.compute_error",
    "بينك_تاسكس_لو_اكسيليراتيون_تاسك_لو_اكسيليراتيون_تاسك": "pink.tasks.low_acceleration_task.LowAccelerationTask",
    "بينك_تاسكس_لو_اكسيليراتيون_تاسك_لو_اكسيليراتيون_تاسك_ضبط_آخر_ينتيجراتيون": "pink.tasks.low_acceleration_task.LowAccelerationTask.set_last_integration",
    "بينك_تاسكس_لو_اكسيليراتيون_تاسك_لو_اكسيليراتيون_تاسك_كومبوت_خطأ": "pink.tasks.low_acceleration_task.LowAccelerationTask.compute_error",
    "بينك_تاسكس_لينير_هولونوميك_تاسك_لينير_هولونوميك_تاسك": "pink.tasks.linear_holonomic_task.LinearHolonomicTask",
    "بينك_تاسكس_لينير_هولونوميك_تاسك_لينير_هولونوميك_تاسك_كومبوت_جاكوبيان": "pink.tasks.linear_holonomic_task.LinearHolonomicTask.compute_jacobian",
    "بينك_تاسكس_لينير_هولونوميك_تاسك_لينير_هولونوميك_تاسك_كومبوت_خطأ": "pink.tasks.linear_holonomic_task.LinearHolonomicTask.compute_error",
    "بينك_تاسكس_مانيبولابيليتي_تاسك_تشيك_ريفولوت_مسار": "pink.tasks.manipulability_task.check_revolute_path",
    "بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك": "pink.tasks.manipulability_task.ManipulabilityTask",
    "بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك_كومبوت_جاكوبيان": "pink.tasks.manipulability_task.ManipulabilityTask.compute_jacobian",
    "بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك_كومبوت_خطأ": "pink.tasks.manipulability_task.ManipulabilityTask.compute_error",
    "بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك_كومبوت_كينيماتيك_هيسيان": "pink.tasks.manipulability_task.ManipulabilityTask.compute_kinematic_hessian",
    "بينك_تاسكس_مانيبولابيليتي_تاسك_مانيبولابيليتي_تاسك_كومبوت_مانيبولابيليتي": "pink.tasks.manipulability_task.ManipulabilityTask.compute_manipulability",
    "بينك_تاسكس_ومنيوهيل_تاسك_ومنيوهيل_تاسك": "pink.tasks.omniwheel_task.OmniwheelTask",
    "بينك_تاسكس_ومنيوهيل_تاسك_ومنيوهيل_تاسك_كومبوت_جاكوبيان": "pink.tasks.omniwheel_task.OmniwheelTask.compute_jacobian",
    "بينك_تاسكس_ومنيوهيل_تاسك_ومنيوهيل_تاسك_كومبوت_خطأ": "pink.tasks.omniwheel_task.OmniwheelTask.compute_error",
    "بينك_فيسواليزاتيون_بدء_فيسير_فيسواليزير": "pink.visualization.start_viser_visualizer",
    "بينك_فيسواليزاتيون_بدء_ميشكات_فيسواليزير": "pink.visualization.start_meshcat_visualizer",
    "بينك_كونفيجوراتيون_كونفيجوراتيون": "pink.configuration.Configuration",
    "بينك_كونفيجوراتيون_كونفيجوراتيون_تشيك_ليميتس": "pink.configuration.Configuration.check_limits",
    "بينك_كونفيجوراتيون_كونفيجوراتيون_جلب_ترانسفورم": "pink.configuration.Configuration.get_transform",
    "بينك_كونفيجوراتيون_كونفيجوراتيون_جلب_ترانسفورم_فرام_إلى_ورلد": "pink.configuration.Configuration.get_transform_frame_to_world",
    "بينك_كونفيجوراتيون_كونفيجوراتيون_جلب_فرام_جاكوبيان": "pink.configuration.Configuration.get_frame_jacobian",
    "بينك_كونفيجوراتيون_كونفيجوراتيون_حدّث": "pink.configuration.Configuration.update",
    "بينك_كونفيجوراتيون_كونفيجوراتيون_ينتيجرات": "pink.configuration.Configuration.integrate",
    "بينك_كونفيجوراتيون_كونفيجوراتيون_ينتيجرات_ينبلاك": "pink.configuration.Configuration.integrate_inplace",
    "بينك_ليميتس_اكسيليراتيون_حد_اكسيليراتيون_حد": "pink.limits.acceleration_limit.AccelerationLimit",
    "بينك_ليميتس_اكسيليراتيون_حد_اكسيليراتيون_حد_ضبط_آخر_ينتيجراتيون": "pink.limits.acceleration_limit.AccelerationLimit.set_last_integration",
    "بينك_ليميتس_اكسيليراتيون_حد_اكسيليراتيون_حد_كومبوت_قب_ينيكواليتيس": "pink.limits.acceleration_limit.AccelerationLimit.compute_qp_inequalities",
    "بينك_ليميتس_حد_حد": "pink.limits.limit.Limit",
    "بينك_ليميتس_حد_حد_كومبوت_قب_ينيكواليتيس": "pink.limits.limit.Limit.compute_qp_inequalities",
    "بينك_ليميتس_فلوتينج_أساس_فيلوسيتي_حد_فلوتينج_أساس_فيلوسيتي_حد": "pink.limits.floating_base_velocity_limit.FloatingBaseVelocityLimit",
    "بينك_ليميتس_فلوتينج_أساس_فيلوسيتي_حد_فلوتينج_أساس_فيلوسيتي_حد_كومبوت_قب_ينيكواليتيس": "pink.limits.floating_base_velocity_limit.FloatingBaseVelocityLimit.compute_qp_inequalities",
    "بينك_ليميتس_فيلوسيتي_حد_فيلوسيتي_حد": "pink.limits.velocity_limit.VelocityLimit",
    "بينك_ليميتس_فيلوسيتي_حد_فيلوسيتي_حد_كومبوت_قب_ينيكواليتيس": "pink.limits.velocity_limit.VelocityLimit.compute_qp_inequalities",
    "بينك_ليميتس_كونفيجوراتيون_حد_كونفيجوراتيون_حد": "pink.limits.configuration_limit.ConfigurationLimit",
    "بينك_ليميتس_كونفيجوراتيون_حد_كونفيجوراتيون_حد_كومبوت_قب_ينيكواليتيس": "pink.limits.configuration_limit.ConfigurationLimit.compute_qp_inequalities",
    "بينك_وتيلس_بروسيس_كوليسيون_أزواج": "pink.utils.process_collision_pairs",
    "بينك_وتيلس_جلب_جوينت_يدكس": "pink.utils.get_joint_idx",
    "بينك_وتيلس_جلب_روت_جوينت_ديم": "pink.utils.get_root_joint_dim",
    "بينك_وتيلس_فيكتور_سباك": "pink.utils.VectorSpace",
    "بينك_وتيلس_كوستوم_كونفيجوراتيون_فيكتور": "pink.utils.custom_configuration_vector",
    "بينك_يكسيبتيونس_بينك_خطأ": "pink.exceptions.PinkError",
    "بينك_يكسيبتيونس_تارجيت_نوت_ضبط": "pink.exceptions.TargetNotSet",
    "بينك_يكسيبتيونس_تاسك_جاكوبيان_نوت_ضبط": "pink.exceptions.TaskJacobianNotSet",
    "بينك_يكسيبتيونس_تاسك_ديفينيتيون_خطأ": "pink.exceptions.TaskDefinitionError",
    "بينك_يكسيبتيونس_فرام_نوت_فاوند": "pink.exceptions.FrameNotFound",
    "بينك_يكسيبتيونس_كونفيجوراتيون_خطأ": "pink.exceptions.ConfigurationError",
    "بينك_يكسيبتيونس_نو_بوسيتيون_حد_بروفيديد": "pink.exceptions.NoPositionLimitProvided",
    "بينك_يكسيبتيونس_نو_سولوتيون_فاوند": "pink.exceptions.NoSolutionFound",
    "بينك_يكسيبتيونس_نوت_ويثين_كونفيجوراتيون_ليميتس": "pink.exceptions.NotWithinConfigurationLimits",
    "بينك_يكسيبتيونس_نيجاتيف_مينيموم_ديستانك": "pink.exceptions.NegativeMinimumDistance",
    "بينك_يكسيبتيونس_ينفاليد_كوليسيون_أزواج": "pink.exceptions.InvalidCollisionPairs",
}

PIN_PINK_CONSTS = {
    "بينك_ليميتس_اكسيليراتيون_حد_TYPE_تشيكينج": "pink.limits.acceleration_limit.TYPE_CHECKING",
    "بينك_ليميتس_حد_TYPE_تشيكينج": "pink.limits.limit.TYPE_CHECKING",
    "بينك_ليميتس_فلوتينج_أساس_فيلوسيتي_حد_TYPE_تشيكينج": "pink.limits.floating_base_velocity_limit.TYPE_CHECKING",
    "بينك_ليميتس_فيلوسيتي_حد_TYPE_تشيكينج": "pink.limits.velocity_limit.TYPE_CHECKING",
    "بينك_ليميتس_كونفيجوراتيون_حد_TYPE_تشيكينج": "pink.limits.configuration_limit.TYPE_CHECKING",
}

IMPORT_MODULES = ['pink', 'pink.barriers.barrier', 'pink.barriers.body_spherical_barrier', 'pink.barriers.position_barrier', 'pink.barriers.self_collision_barrier', 'pink.configuration', 'pink.exceptions', 'pink.limits.acceleration_limit', 'pink.limits.configuration_limit', 'pink.limits.floating_base_velocity_limit', 'pink.limits.limit', 'pink.limits.velocity_limit', 'pink.solve_ik', 'pink.tasks.com_task', 'pink.tasks.damping_task', 'pink.tasks.frame_task', 'pink.tasks.joint_coupling_task', 'pink.tasks.joint_velocity_task', 'pink.tasks.linear_holonomic_task', 'pink.tasks.low_acceleration_task', 'pink.tasks.manipulability_task', 'pink.tasks.omniwheel_task', 'pink.tasks.posture_task', 'pink.tasks.relative_frame_task', 'pink.tasks.rolling_task', 'pink.tasks.task', 'pink.utils', 'pink.visualization']
IMPORT_CHECK = r"(?<![\w.])(?:pink)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIN_PINK_HELP = [
    "# pin_pink - مكتبة pink للغة APL",
]

_PIN_PINK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pin_pink_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIN_PINK_CONSTS:
        return PIN_PINK_CONSTS[word]
    if word in PIN_PINK_FUNCS:
        return PIN_PINK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIN_PINK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIN_PINK_TOKEN.sub(_pin_pink_replace, text)
