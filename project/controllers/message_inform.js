var Controller = require("../core/controller.js");

/**
 * 消息通知
 */
class Message_inform extends Controller {
	/**
	 * 构造函数
	 * @param {Object} config 配置参数
	 */
	constructor(config) {
		// 传参给父类构造函数
		super(
			Object.assign({
					// 选择的模板那路径模板
					tpl: "./message_inform/",
					// 选择的服务
					service: "message_inform",
				},
				config
			)
		);
	}
}

module.exports = Message_inform;
