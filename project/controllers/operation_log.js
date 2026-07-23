var Controller = require('../core/controller.js');

/**
 * 操作日志
 */
class Operation_log extends Controller {
	/**
	 * 构造函数
	 * @param {Object} config 配置参数
	 */
	constructor(config) {
		// 传参给父类构造函数
		super(Object.assign({
			// 选择的模板那路径模板
			tpl: './operation_log/',
			// 选择的服务
			service: 'operation_log'
		}, config));
	}
}

module.exports = Operation_log;