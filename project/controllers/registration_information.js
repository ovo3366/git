var Controller = require('../core/controller.js');

/**
 * 报名信息控制器
 */
class Registration_information extends Controller {
	/**
	 * 构造函数
	 * @param {Object} config 配置参数
	 */
	constructor(config) {
		// 传参给父类构造函数
		super(Object.assign({
			// 选择的模板那路径模板
			tpl: './registration_information/',
			// 选择的服务
			service: 'registration_information',
			// 互动
			interact: [undefined],
		}, config));
	}
}
/**
 * 重写增加方法
 * @param {Object} ctx
 * @return {Object} 返回json-rpc格式结果
 */
Registration_information.prototype.add = async function(ctx) {
	var result = await this.service.add(ctx.request.body, this.config);

	if (this.service.error) {
		return {
			error: this.service.error,
		};
	}
	var max = await $.services["registration_information"].get_list({}, {
		orderby: "`registration_information_id` desc"
	});
	max = max[0]['registration_information_id'];
	var select = await this.service.run("SELECT count(*) as count FROM `club_activities` INNER JOIN `registration_information` ON club_activities.activity_name=registration_information.activity_name WHERE club_activities.event_spots < registration_information.number_of_registrations AND registration_information.registration_information_id=".replace("&#60;","<")+max);
	if(select[0]['count'] > 0){
		var sql = "delete from "+"registration_information"+" WHERE "+"registration_information_id"+" =" + max;
		select = await this.service.run(sql);
		return {
			error: {message: "名额已满!"},
		};
	}
	await this.service.run("UPDATE `club_activities` INNER JOIN `registration_information` ON club_activities.activity_name=registration_information.activity_name SET club_activities.event_spots= club_activities.event_spots - registration_information.number_of_registrations WHERE registration_information.registration_information_id=" + max);

	return {
		result,
	};
}





module.exports = Registration_information;
