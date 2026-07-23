var Controller = require("../core/controller.js");

/**
 * 消息通知
 */
class Releasing_notices extends Controller {
	/**
	 * 构造函数
	 * @param {Object} config 配置参数
	 */
	constructor(config) {
		// 传参给父类构造函数
		super(
			Object.assign({
					// 选择的模板那路径模板
					tpl: "./releasing_notices/",
					// 选择的服务
					service: "releasing_notices",
				},
				config
			)
		);
	}
}

module.exports = Releasing_notices;
